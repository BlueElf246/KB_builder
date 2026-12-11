// Tầng 1 spec 004-clipper-rendered-html — SVG client-side "đáng lưu" thành attachment.
// extractDiagrams(doc, { slug? }) -> { files: [{ name, svg }] }
//   Tìm inline <svg> đáng lưu (viewBox/width ≥ 200px VÀ có text/foreignObject), serialize giữ nguyên
//   style + foreignObject + viewBox, chuẩn hoá id Mermaid ngẫu nhiên (mermaid-* → mermaid-<N>) để hai
//   lần render khác id vẫn cho cùng file (FR-009), rồi THAY svg trong DOM bằng một <p> chứa embed
//   `![[<tên>.svg]]` — chỗ Defuddle giữ được vị trí trong markdown.
//   Có `slug` → tên `<slug>-<N>.svg`; không → tên giữ chỗ `kb-svg-N.svg` (caller đổi tên sau khi biết slug).
// Không gọi mạng (tầng 2 scan); không đụng `<img>` thật (FR-3) và icon nhỏ.
const MIN_W = 200;

function svgWidth(svg) {
  const vb = (svg.getAttribute('viewBox') || '').trim().split(/[\s,]+/).map(Number);
  if (vb.length === 4 && Number.isFinite(vb[2]) && vb[2] > 0) return vb[2];
  const w = parseFloat(svg.getAttribute('width') || '');
  return Number.isFinite(w) ? w : 0;
}

function hasText(svg) {
  return !!svg.querySelector('text, foreignObject') || svg.textContent.trim().length > 0;
}

function isDiagram(svg) {
  return svgWidth(svg) >= MIN_W && hasText(svg);
}

export function extractDiagrams(doc, { slug } = {}) {
  const files = [];
  for (const svg of [...doc.querySelectorAll('svg')]) {
    if (!isDiagram(svg)) continue;
    const n = files.length + 1;
    const name = slug ? `${slug}-${n}.svg` : `kb-svg-${n}.svg`;
    // Serialize bằng XMLSerializer (namespace-aware) — Obsidian nạp SVG qua <img> cần XML hợp lệ;
    // outerHTML của jsdom serialize kiểu HTML nên `<br>` trong foreignObject làm gãy XML
    // (bug 2, 2026-12-10: cả 7 SVG DeepWiki đều "unexpected close tag").
    const svgStr = new doc.defaultView.XMLSerializer()
      .serializeToString(svg)
      // Chuẩn hoá MỌI token `mermaid-<gì đó>` (id thuộc tính + CSS selector trong <style>) — id gốc sinh
      // ngẫu nhiên mỗi lần render nên phải quy về mermaid-<N> cho hai lần render khác id cho cùng file.
      .replace(/mermaid-[A-Za-z0-9_.\-]+/g, `mermaid-${n}`);
    files.push({ name, svg: svgStr });
    // DeepWiki bọc sơ đồ trong <pre> (Defuddle sẽ biến thành fence code) — nếu pre chỉ chứa svg thì
    // thay cả pre bằng embed, không thì chỉ thay svg (bảo toàn code thật quanh sơ đồ)
    const pre = svg.closest('pre');
    const onlySvg = pre && pre.textContent.trim() === svg.textContent.trim();
    const p = doc.createElement('p');
    p.textContent = `![[${name}]]`;
    (onlySvg ? pre : svg).replaceWith(p);
  }
  return { files };
}
