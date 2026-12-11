"""
Crawl tất cả link xuất hiện trên một trang docs (mặc định: https://docs.databricks.com/aws/en)
theo BFS tới độ sâu tối đa (mặc định 10).

- Chỉ ĐI VÀO (fetch) các trang cùng domain và nằm dưới prefix của URL gốc (vd /aws/en/...),
  nhưng GHI LẠI mọi link tìm thấy (kể cả link ngoài domain) vào file kết quả.
- Có thể nạp thêm URL từ sitemap.xml (--sitemap) để lấy được nhiều link nhất.
- Tôn trọng robots.txt, có delay + số luồng giới hạn để không spam server.
- Ghi kết quả dần ra CSV, có thể dừng (Ctrl+C) và vẫn giữ được phần đã crawl.

Cách dùng:
    python crawl_links.py                                   # mặc định depth=10
    python crawl_links.py --max-pages 50 --depth 2          # chạy thử
    python crawl_links.py --sitemap --workers 8 --delay 0.2

Output (thư mục --out, mặc định ./output):
    pages.csv     : url, depth, status, title, parent      (các trang đã fetch)
    edges.csv     : from_url, to_url, anchor_text, internal (mọi link tìm thấy)
    all_links.txt : danh sách link duy nhất (đã chuẩn hoá), sắp xếp
"""
import argparse
import csv
import os
import re
import sys
import threading
import time
import xml.etree.ElementTree as ET
from collections import deque
from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait
from urllib import robotparser
from urllib.parse import urljoin, urldefrag, urlparse, urlunparse

import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (compatible; docs-link-crawler/1.0)"
SKIP_EXT = (
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".pdf", ".zip", ".gz",
    ".css", ".js", ".json", ".xml", ".mp4", ".mp3", ".woff", ".woff2", ".ttf", ".ipynb",
    ".dbc", ".csv", ".txt", ".tar",
)


def normalize(url: str) -> str:
    """Bỏ #fragment, chuẩn hoá scheme/host lowercase, bỏ '/' thừa cuối path."""
    url, _ = urldefrag(url)
    p = urlparse(url)
    path = p.path or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path[:-1]
    return urlunparse((p.scheme.lower(), p.netloc.lower(), path, "", p.query, ""))


class Crawler:
    def __init__(self, args):
        self.args = args
        self.root = normalize(args.url)
        rp = urlparse(self.root)
        self.host = rp.netloc
        self.prefix = args.prefix if args.prefix is not None else rp.path
        self.session = requests.Session()
        self.session.headers["User-Agent"] = UA
        self.seen = set()          # URL đã đưa vào hàng đợi
        self.all_links = set()     # mọi link tìm thấy
        self.lock = threading.Lock()
        self.robots = robotparser.RobotFileParser()
        self.pages_done = 0

        os.makedirs(args.out, exist_ok=True)
        self.f_pages = open(os.path.join(args.out, "pages.csv"), "w", newline="", encoding="utf-8")
        self.f_edges = open(os.path.join(args.out, "edges.csv"), "w", newline="", encoding="utf-8")
        self.w_pages = csv.writer(self.f_pages)
        self.w_edges = csv.writer(self.f_edges)
        self.w_pages.writerow(["url", "depth", "status", "title", "parent"])
        self.w_edges.writerow(["from_url", "to_url", "anchor_text", "internal"])

    # ---------- phạm vi ----------
    def in_scope(self, url: str) -> bool:
        p = urlparse(url)
        if p.scheme not in ("http", "https") or p.netloc != self.host:
            return False
        if not p.path.startswith(self.prefix):
            return False
        # URL ảo do link đổi cloud/ngôn ngữ dạng tương đối: /aws/en/gcp/en/..., /aws/en/aws/ja/...
        if re.search(r"/(aws|gcp|azure)/[a-z]{2}(-[a-z]{2})?(/|$)", p.path[len(self.prefix):]):
            return False
        if p.path.lower().endswith(SKIP_EXT):
            return False
        if not self.args.ignore_robots and not self.robots.can_fetch(UA, url):
            return False
        return True

    def load_robots(self):
        try:
            self.robots.set_url(f"https://{self.host}/robots.txt")
            self.robots.read()
        except Exception as e:  # noqa: BLE001
            print(f"[warn] không đọc được robots.txt: {e}", file=sys.stderr)
            self.args.ignore_robots = True

    def sitemap_urls(self):
        """Đọc sitemap.xml (kể cả sitemap index lồng nhau)."""
        out, todo, done = [], deque([f"https://{self.host}/sitemap.xml"]), set()
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        while todo:
            sm = todo.popleft()
            if sm in done:
                continue
            done.add(sm)
            try:
                r = self.session.get(sm, timeout=30)
                r.raise_for_status()
                root = ET.fromstring(r.content)
            except Exception as e:  # noqa: BLE001
                print(f"[warn] sitemap {sm}: {e}", file=sys.stderr)
                continue
            for loc in root.iter(f"{ns}loc"):
                u = (loc.text or "").strip()
                if u.endswith(".xml"):
                    todo.append(u)
                else:
                    out.append(normalize(u))
        print(f"[sitemap] {len(out)} URL từ {len(done)} sitemap")
        return out

    # ---------- fetch 1 trang ----------
    def fetch(self, url: str):
        err = "retry exhausted (429/503)"
        for attempt in range(3):
            try:
                r = self.session.get(url, timeout=30, allow_redirects=True)
                if r.status_code in (429, 503):
                    time.sleep(2 ** attempt * 2)
                    continue
                ctype = r.headers.get("Content-Type", "")
                if r.status_code != 200 or "html" not in ctype:
                    return r.status_code, normalize(r.url), "", []
                soup = BeautifulSoup(r.text, "html.parser")
                title = soup.title.get_text(strip=True) if soup.title else ""
                base = normalize(r.url)
                links = []
                for a in soup.find_all("a", href=True):
                    href = a["href"].strip()
                    if href.startswith(("mailto:", "tel:", "javascript:", "#")) or not href:
                        continue
                    links.append((normalize(urljoin(r.url, href)), a.get_text(" ", strip=True)[:200]))
                return r.status_code, base, title, links
            except requests.RequestException as e:
                err = str(e)
                time.sleep(2 ** attempt)
        return f"ERR {err[:80]}", url, "", []

    # ---------- BFS ----------
    def run(self):
        if not self.args.ignore_robots:
            self.load_robots()

        frontier = deque([(self.root, 0, "")])
        self.seen.add(self.root)
        if self.args.sitemap:
            for u in self.sitemap_urls():
                if u not in self.seen and self.in_scope(u):
                    self.seen.add(u)
                    self.all_links.add(u)
                    frontier.append((u, 1, "sitemap"))

        max_pages = self.args.max_pages
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=self.args.workers) as pool:
            running = {}
            try:
                while frontier or running:
                    while frontier and len(running) < self.args.workers and (
                        not max_pages or self.pages_done + len(running) < max_pages
                    ):
                        url, depth, parent = frontier.popleft()
                        running[pool.submit(self.fetch, url)] = (url, depth, parent)
                        time.sleep(self.args.delay)
                    if not running:
                        break
                    done, _ = wait(running, return_when=FIRST_COMPLETED)
                    for fut in done:
                        url, depth, parent = running.pop(fut)
                        status, final_url, title, links = fut.result()
                        self.pages_done += 1
                        self.w_pages.writerow([url, depth, status, title, parent])
                        for link, text in links:
                            internal = self.in_scope(link)
                            self.w_edges.writerow([url, link, text, int(internal)])
                            self.all_links.add(link)
                            if internal and depth + 1 <= self.args.depth and link not in self.seen:
                                self.seen.add(link)
                                frontier.append((link, depth + 1, url))
                        if self.pages_done % 25 == 0:
                            self.f_pages.flush(); self.f_edges.flush()
                            rate = self.pages_done / max(time.time() - t0, 1e-6)
                            print(f"[{self.pages_done} trang | hàng đợi {len(frontier)} | "
                                  f"{len(self.all_links)} link | {rate:.1f} trang/s] depth={depth} {url}")
            except KeyboardInterrupt:
                print("\n[!] Dừng theo yêu cầu, đang lưu kết quả...")
                for f in running:
                    f.cancel()
        self.finish(time.time() - t0, len(frontier))

    def finish(self, elapsed, left):
        self.f_pages.close(); self.f_edges.close()
        path = os.path.join(self.args.out, "all_links.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(sorted(self.all_links)))
        internal = sum(1 for u in self.all_links if urlparse(u).netloc == self.host)
        print(f"\nXong trong {elapsed:.0f}s: fetch {self.pages_done} trang, "
              f"{len(self.all_links)} link duy nhất ({internal} cùng domain), còn {left} trong hàng đợi.")
        print(f"Kết quả: {os.path.abspath(self.args.out)}")


def main():
    for s in (sys.stdout, sys.stderr):  # console Windows (cp1252) không in được tiếng Việt
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    ap =argparse.ArgumentParser(description="BFS crawl link của một site docs")
    ap.add_argument("--url", default="https://docs.databricks.com/aws/en")
    ap.add_argument("--depth", type=int, default=10, help="độ sâu tối đa (mặc định 10)")
    ap.add_argument("--prefix", default=None,
                    help="chỉ crawl path bắt đầu bằng prefix này (mặc định = path của --url; '/' = cả domain)")
    ap.add_argument("--max-pages", type=int, default=0, help="giới hạn số trang fetch (0 = không giới hạn)")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--delay", type=float, default=0.1, help="nghỉ giữa các request (giây)")
    ap.add_argument("--sitemap", action="store_true", help="nạp thêm URL từ sitemap.xml")
    ap.add_argument("--ignore-robots", action="store_true")
    ap.add_argument("--out", default="output")
    Crawler(ap.parse_args()).run()


if __name__ == "__main__":
    main()
