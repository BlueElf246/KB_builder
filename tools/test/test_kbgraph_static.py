"""Tầng 2 cho spec 002: kiểm tĩnh mã nguồn các mô-đun kbgraph (import cho phép, không mạng, chỗ ghi file)."""
import ast
import sys
import unittest

import helpers

MODULES = ["kblib/textindex.py", "kblib/embed.py", "kblib/store.py", "kblib/graph.py", "kblib/retrieve.py",
           "kblib/evaluate.py", "kb_graph.py"]
APP_MODULES = ["kbgraph_test_app.py", "kbgraph_app_api.py"]   # spec 003 — app thử US2
STDLIB = set(sys.stdlib_module_names)
NETWORK = {"socket", "urllib", "http", "requests", "ssl", "ftplib", "smtplib", "httpx", "aiohttp"}
# App phục vụ HTTP cục bộ: cho phép http.server và urllib.parse (không phải mạng ra ngoài)
APP_NETWORK_OK = {"http.server", "http", "urllib.parse"}
WRITE_ATTRS = {"write_text", "write_bytes", "unlink", "rmdir", "rename", "replace", "mkdir", "touch"}
# Chỗ được phép ghi file: (module, hàm)
WRITE_ALLOWED = {("kblib/store.py", "open_db"), ("kb_graph.py", "cmd_eval")}


def tree(rel):
    return ast.parse((helpers.TOOLS / rel).read_text(encoding="utf-8"), filename=rel)


def functions(t):
    for node in ast.walk(t):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield node


class TestImports(unittest.TestCase):
    def test_only_stdlib_kblib_and_lazy_fastembed(self):
        for rel in MODULES:
            t = tree(rel)
            lazy = {("kblib/embed.py", "_import_fastembed"): "fastembed", ("kblib/retrieve.py", "_numpy"): "numpy"}
            lazy_ok = {(id(n), mod) for f in functions(t) for (r, fn), mod in lazy.items()
                       if rel == r and f.name == fn for n in ast.walk(f)}
            for node in ast.walk(t):
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom):
                    if node.level:  # import tương đối trong kblib
                        continue
                    names = [(node.module or "").split(".")[0]]
                else:
                    continue
                for n in names:
                    if n in ("fastembed", "numpy"):
                        self.assertIn((id(node), n), lazy_ok, f"{rel}:{node.lineno} import {n} ngoài hàm nạp lười")
                    else:
                        self.assertTrue(n in STDLIB or n == "kblib", f"{rel}:{node.lineno} import {n}")

    def test_no_network_modules(self):  # FR-007
        for rel in MODULES:
            for node in ast.walk(tree(rel)):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
                    for m in mods:
                        self.assertNotIn(m.split(".")[0], NETWORK, f"{rel}:{node.lineno} {m}")


class TestWrites(unittest.TestCase):
    def test_file_writes_only_in_allowed_functions(self):  # FR-006
        for rel in MODULES:
            t = tree(rel)
            for f in functions(t):
                for node in ast.walk(f):
                    if not isinstance(node, ast.Call):
                        continue
                    fn = node.func
                    bad = None
                    if isinstance(fn, ast.Attribute) and fn.attr in WRITE_ATTRS:
                        bad = fn.attr
                    elif isinstance(fn, ast.Name) and fn.id == "open":
                        mode = node.args[1] if len(node.args) > 1 else next(
                            (k.value for k in node.keywords if k.arg == "mode"), None)
                        if isinstance(mode, ast.Constant) and any(c in str(mode.value) for c in "wax+"):
                            bad = "open(w)"
                    elif isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and \
                            fn.value.id in ("os", "shutil") and fn.attr in {"remove", "unlink", "rename", "replace",
                                                                           "rmtree", "move", "copy", "copy2",
                                                                           "makedirs", "mkdir"}:
                        bad = f"{fn.value.id}.{fn.attr}"
                    if bad and fn_name_is_str_method(node):
                        continue
                    if bad:
                        self.assertIn((rel, f.name), WRITE_ALLOWED, f"{rel}:{node.lineno} {bad} trong {f.name}")

    def test_cmd_eval_writes_only_reports(self):
        src = (helpers.TOOLS / "kb_graph.py").read_text(encoding="utf-8")
        self.assertIn('vault / "reports" / f"kbgraph-eval-{today}.md"', src)

    def test_db_path_under_cache(self):
        src = (helpers.TOOLS / "kb_graph.py").read_text(encoding="utf-8")
        self.assertIn('"tools" / "_cache" / "kbgraph" / "kbgraph.db"', src)


def fn_name_is_str_method(call: ast.Call) -> bool:
    """`"...".replace(...)` và `text.replace("\\r", "")` là thao tác chuỗi, không phải ghi file."""
    fn = call.func
    if not isinstance(fn, ast.Attribute) or fn.attr != "replace":
        return False
    return len(call.args) == 2 and all(isinstance(a, ast.Constant) and isinstance(a.value, str) for a in call.args)


class TestSingleGoldReader(unittest.TestCase):
    def test_new_modules_do_not_parse_gold_headings_themselves(self):  # FR-002, C5
        for rel in MODULES:
            src = (helpers.TOOLS / rel).read_text(encoding="utf-8")
            self.assertNotIn('re.compile(r"^(#{1,6})', src, rel)


class TestAppStatic(unittest.TestCase):
    """Tầng 2 cho spec 003 — app thử US2: chỉ import stdlib/kblib/app_api, không ghi file, không mạng ngoài local."""

    def test_app_imports_only_stdlib_kblib_and_api_module(self):
        for rel in APP_MODULES:
            t = tree(rel)
            for node in ast.walk(t):
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom):
                    if node.level:
                        continue
                    names = [(node.module or "").split(".")[0]]
                else:
                    continue
                for n in names:
                    self.assertTrue(n in STDLIB or n in ("kblib", "kbgraph_app_api"),
                                    f"{rel}:{node.lineno} import {n}")

    def test_app_no_network_modules(self):
        for rel in APP_MODULES:
            for node in ast.walk(tree(rel)):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
                    for m in mods:
                        if m in APP_NETWORK_OK or m.split(".")[0] in APP_NETWORK_OK:
                            continue   # http.server / urllib.parse: phục vụ HTTP cục bộ, không phải mạng ra ngoài
                        self.assertNotIn(m.split(".")[0], NETWORK, f"{rel}:{node.lineno} {m}")

    def test_app_writes_no_files(self):  # FR-006
        for rel in APP_MODULES:
            t = tree(rel)
            for f in functions(t):
                for node in ast.walk(f):
                    if not isinstance(node, ast.Call):
                        continue
                    fn = node.func
                    bad = None
                    if isinstance(fn, ast.Attribute) and fn.attr in WRITE_ATTRS:
                        bad = fn.attr
                    elif isinstance(fn, ast.Name) and fn.id == "open":
                        mode = node.args[1] if len(node.args) > 1 else next(
                            (k.value for k in node.keywords if k.arg == "mode"), None)
                        if isinstance(mode, ast.Constant) and any(c in str(mode.value) for c in "wax+"):
                            bad = "open(w)"
                    if bad and fn_name_is_str_method(node):
                        continue
                    self.assertIsNone(bad, f"{rel}:{node.lineno} {bad} trong {f.name}")


if __name__ == "__main__":
    unittest.main()
