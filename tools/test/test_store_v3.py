"""Tầng 1 cho spec 005 (T007): schema v3 — sections.parent_id; mở DB v2 cũ migrate lên, giữ vector."""
import sqlite3
import struct
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  (nạp sys.path tools/)
from kblib import store as S

V2_DDL = [
    "CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)",
    "CREATE TABLE articles(id TEXT PRIMARY KEY, topic TEXT, title TEXT, updated TEXT, mtime REAL,"
    " article_degree INTEGER, hub INTEGER)",
    "CREATE TABLE sections(id TEXT PRIMARY KEY, article TEXT, title TEXT, level INTEGER, line INTEGER,"
    " cites TEXT, description TEXT, embed_sha1 TEXT, body_lead TEXT)",
    "CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT, rel TEXT, reason TEXT, line INTEGER, hub INTEGER)",
    "CREATE TABLE dropped(from_id TEXT, to_id TEXT, rel TEXT, line INTEGER, article TEXT, reason TEXT)",
    "CREATE VIRTUAL TABLE fts USING fts5(id UNINDEXED, heading, description, article_title)",
    "CREATE TABLE vectors(section_id TEXT PRIMARY KEY, model TEXT, dim INTEGER, sha1 TEXT, vec BLOB)",
]


def _make_v2(path: Path) -> None:
    con = sqlite3.connect(str(path))
    for stmt in V2_DDL:
        con.execute(stmt)
    con.execute("INSERT INTO meta VALUES ('version', '2')")
    con.execute("INSERT INTO articles VALUES ('alpha/bai','alpha','Bài','2026-12-10',0,0,0)")
    con.execute("INSERT INTO sections VALUES ('alpha/bai#Auto CDC','alpha/bai','Auto CDC',3,10,'[]','mô tả',"
                "'abc','thân bài')")
    con.execute("INSERT INTO fts VALUES ('alpha/bai#Auto CDC','auto cdc','mô ta','bai')")
    vec = struct.pack("4f", 0.5, 0.5, 0.5, 0.5)
    con.execute("INSERT INTO vectors VALUES ('alpha/bai#Auto CDC','m',4,'abc',?)", (vec,))
    con.commit()
    con.close()


def _make_v4(path: Path) -> None:
    """DB v4 (có fts_code) — dùng để kiểm hạ 4→3 khi bỏ US1."""
    _make_v2(path)
    con = sqlite3.connect(str(path))
    con.execute("INSERT OR REPLACE INTO meta VALUES ('version', '4')")
    con.execute("CREATE VIRTUAL TABLE fts_code USING fts5(id UNINDEXED, code, front)")
    con.execute("INSERT INTO fts_code VALUES ('x','def f','')")
    con.commit()
    con.close()


class TestSchemaV3(unittest.TestCase):
    def test_version_là_3(self):
        self.assertEqual(S.SCHEMA_VERSION, 3)

    def test_db_mới_có_parent_id(self):
        with tempfile.TemporaryDirectory() as td:
            con = S.open_db(Path(td) / "k.db", create=True)
            cols = [r[1] for r in con.execute("PRAGMA table_info(sections)")]
            self.assertIn("parent_id", cols)
            fcols = [r[1] for r in con.execute("PRAGMA table_info(fts)")]
            self.assertEqual(fcols, ["id", "heading", "description", "article_title"])
            tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            self.assertNotIn("fts_code", tables, "US1 đã bỏ — không được còn fts_code")
            con.close()


class TestMigrate(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.db = Path(self._td.name) / "k.db"

    def tearDown(self):
        self._td.cleanup()

    def test_v2_lên_v3_có_parent_id_và_giữ_vector(self):
        _make_v2(self.db)
        con = S.open_db(self.db)
        self.assertEqual(con.execute("SELECT value FROM meta WHERE key='version'").fetchone()[0], "3")
        self.assertEqual(con.execute("SELECT parent_id FROM sections WHERE id='alpha/bai#Auto CDC'").fetchone()[0], "")
        self.assertEqual(con.execute("SELECT COUNT(*) FROM vectors").fetchone()[0], 1)
        self.assertEqual(con.execute("SELECT id FROM fts WHERE fts MATCH 'cdc'").fetchall(),
                         [("alpha/bai#Auto CDC",)])
        con.close()

    def test_v4_hạ_v3_bỏ_fts_code(self):
        _make_v4(self.db)
        con = S.open_db(self.db)
        self.assertEqual(con.execute("SELECT value FROM meta WHERE key='version'").fetchone()[0], "3")
        tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertNotIn("fts_code", tables)
        self.assertEqual(con.execute("SELECT COUNT(*) FROM vectors").fetchone()[0], 1)
        con.close()

    def test_bản_mới_lạ_không_hạ(self):
        with tempfile.TemporaryDirectory() as td:
            db2 = Path(td) / "x.db"
            _make_v4(db2)
            con = S.open_db(db2)
            con.close()
            con = S.open_db(db2)   # mở lại: version đã 3, không migrate lần hai
            self.assertEqual(con.execute("SELECT value FROM meta WHERE key='version'").fetchone()[0], "3")
            con.close()


if __name__ == "__main__":
    unittest.main()
