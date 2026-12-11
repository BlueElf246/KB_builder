import io
import json
import re
import unittest
from unittest import mock

import helpers
import kb_graph
from kblib import embed, graph as G, store

FIX = helpers.fixture("kbgraph")


def run(argv, *, vault=FIX, embedder_factory=None):
    out, err = io.StringIO(), io.StringIO()
    code = kb_graph.main(argv, embedder_factory=embedder_factory, vault=vault, out=out, err=err)
    return code, out.getvalue(), err.getvalue()


class TestStatsFromGold(unittest.TestCase):
    def test_report_matches_fixture(self):
        code, out, err = run(["stats", "--from-gold", "--hub-degree", "3"])
        self.assertEqual(code, 0, err)
        self.assertIn("bài: 7", out)
        self.assertIn("section: 15", out)
        self.assertIn("cạnh section: 4", out)
        self.assertIn("cạnh bài ↔ bài: 9 (trong đó cạnh hub: 5)", out)
        self.assertIn("hub (bậc > 3): alpha/hubby", out)
        self.assertIn("beta/nolinks", out)

    def test_every_dropped_edge_is_listed_with_reason(self):  # SC-005
        code, out, _ = run(["stats", "--from-gold", "--hub-degree", "3"])
        self.assertIn("cạnh bị bỏ: 6", out)
        for reason in ("endpoint_not_heading", "bad_relation_name", "article_not_found",
                       "article_ambiguous", "self_link", "topic_link"):
            self.assertIn(f"[{reason}]", out)

    def test_hash_is_stable_and_hex(self):
        _, a, _ = run(["stats", "--from-gold", "--hub-degree", "3", "--hash"])
        _, b, _ = run(["stats", "--from-gold", "--hub-degree", "3", "--hash"])
        ha = re.search(r"structure_hash: ([0-9a-f]{40})", a)
        self.assertTrue(ha)
        self.assertEqual(ha.group(1), re.search(r"structure_hash: ([0-9a-f]{40})", b).group(1))

    def test_hash_changes_with_hub_setting(self):
        _, a, _ = run(["stats", "--from-gold", "--hub-degree", "3", "--hash"])
        _, b, _ = run(["stats", "--from-gold", "--hub-degree", "100", "--hash"])
        self.assertNotEqual(re.search(r"structure_hash: (\w+)", a).group(1),
                            re.search(r"structure_hash: (\w+)", b).group(1))

    def test_writes_nothing(self):  # FR-006
        before = helpers.tree_sha(FIX)
        run(["stats", "--from-gold", "--hub-degree", "3", "--hash"])
        self.assertEqual(helpers.tree_sha(FIX), before)
        self.assertFalse((FIX / "tools").exists())


class TestStatsFromDb(unittest.TestCase):
    def test_missing_db_exit_3_names_build(self):
        with helpers.TempVault() as v:
            code, out, err = run(["stats"], vault=v.root)
        self.assertEqual(code, 3)
        self.assertIn("build --apply", err)

    def test_reads_db_and_reports_stale(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            v.copy(FIX / "silver", "silver")
            con = store.open_db(kb_graph.db_path(v.root), create=True)
            store.save_graph(con, G.build(v.root, hub_degree=3), built="2026-12-07T10:00:00")
            con.close()
            code, out, err = run(["stats", "--hash"], vault=v.root)
            self.assertEqual(code, 0, err)
            self.assertIn("dựng lúc 2026-12-07T10:00:00", out)
            self.assertIn("bài đổi từ lần dựng: 0", out)
            self.assertRegex(out, r"structure_hash: [0-9a-f]{40}")
            p = v.root / "gold/alpha/guide.md"
            p.write_text(p.read_text(encoding="utf-8").replace("updated: 2026-12-02", "updated: 2026-12-20"),
                         encoding="utf-8", newline="\n")
            _, out2, _ = run(["stats"], vault=v.root)
            self.assertIn("bài đổi từ lần dựng: 1", out2)
            self.assertIn("alpha/guide", out2)


class TestModelCommand(unittest.TestCase):
    def test_status_not_available(self):
        def factory(model):
            raise embed.EmbedderUnavailable("thiếu thư viện. Chạy: pip install x")
        code, out, _ = run(["model", "--status"], embedder_factory=factory)
        self.assertEqual(code, 3)
        self.assertIn("chưa dùng được", out)
        self.assertIn("pip install x", out)

    def test_status_ready(self):
        code, out, _ = run(["model", "--status"], embedder_factory=lambda m: helpers.FakeEmbedder())
        self.assertEqual(code, 0)
        self.assertIn("đã tải, số chiều 64", out)

    def test_download_success_and_failure(self):
        with mock.patch.object(embed, "download_model", return_value=384) as dl:
            code, out, _ = run(["model", "--download"])
        self.assertEqual(code, 0)
        self.assertIn("đã tải, số chiều 384", out)
        dl.assert_called_once_with(embed.DEFAULT_MODEL)
        with mock.patch.object(embed, "download_model", side_effect=embed.EmbedderUnavailable("thiếu thư viện")):
            code, _, err = run(["model", "--download"])
        self.assertEqual(code, 3)
        self.assertIn("thiếu thư viện", err)

    def test_status_does_not_download(self):
        with mock.patch.object(embed, "download_model") as dl:
            run(["model", "--status"], embedder_factory=lambda m: helpers.FakeEmbedder())
        dl.assert_not_called()


def vault_copy(v):
    v.copy(FIX / "gold", "gold")
    v.copy(FIX / "silver", "silver")
    return v.root


class Named(helpers.FakeEmbedder):
    def __init__(self, name):
        super().__init__()
        self.name = name


class TestBuild(unittest.TestCase):
    def test_dry_run_writes_nothing_and_does_not_embed(self):
        emb = helpers.FakeEmbedder()
        with helpers.TempVault() as v:
            root = vault_copy(v)
            code, out, err = run(["build", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: emb)
            self.assertEqual(code, 0, err)
            self.assertIn("chưa ghi gì", out)
            self.assertIn("vector cần tính: 15/15", out)
            self.assertFalse(kb_graph.db_path(root).exists())
        self.assertEqual(emb.calls, 0)

    def test_apply_writes_db_and_vectors_for_every_section(self):
        emb = helpers.FakeEmbedder()
        with helpers.TempVault() as v:
            root = vault_copy(v)
            code, out, err = run(["build", "--apply", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: emb)
            self.assertEqual(code, 0, err)
            self.assertIn("vector đã tính: 15, dùng lại: 0", out)
            con = store.open_db(kb_graph.db_path(root))
            self.assertEqual(store.vectors_needed(con, "fake"), [])
            con.close()
        self.assertEqual(emb.texts, 15)

    def test_second_build_same_hash_and_no_embedding(self):  # FR-021, SC-003
        emb = helpers.FakeEmbedder()
        with helpers.TempVault() as v:
            root = vault_copy(v)
            args = ["build", "--apply", "--hub-degree", "3"]
            _, out1, _ = run(args, vault=root, embedder_factory=lambda m: emb)
            texts_after_first = emb.texts
            _, out2, _ = run(args, vault=root, embedder_factory=lambda m: emb)
            h = lambda o: re.search(r"structure_hash: ([0-9a-f]{40})", o).group(1)  # noqa: E731
            self.assertEqual(h(out1), h(out2))
            self.assertIn("vector đã tính: 0, dùng lại: 15", out2)
            self.assertEqual(emb.texts, texts_after_first)

    def test_changed_description_reembeds_only_that_section(self):  # FR-021
        emb = helpers.FakeEmbedder()
        with helpers.TempVault() as v:
            root = vault_copy(v)
            args = ["build", "--apply", "--hub-degree", "3"]
            run(args, vault=root, embedder_factory=lambda m: emb)
            before = emb.texts
            p = root / "silver/alpha/doc-a.md"
            p.write_text(p.read_text(encoding="utf-8").replace("Cách bắt đầu sử dụng hệ thống",
                                                              "Cách khởi động hệ thống nhanh"),
                         encoding="utf-8", newline="\n")
            _, out, _ = run(args, vault=root, embedder_factory=lambda m: emb)
            self.assertIn("vector đã tính: 1, dùng lại: 14", out)
            self.assertEqual(emb.texts, before + 1)

    def test_other_model_reembeds_everything(self):
        with helpers.TempVault() as v:
            root = vault_copy(v)
            args = ["build", "--apply", "--hub-degree", "3"]
            run(args, vault=root, embedder_factory=lambda m: Named("model-a"))
            _, out, _ = run(args, vault=root, embedder_factory=lambda m: Named("model-b"))
            self.assertIn("vector đã tính: 15, dùng lại: 0", out)

    def test_missing_embedder_stops_without_creating_db(self):  # FR-020
        def factory(model):
            raise embed.EmbedderUnavailable("model chưa tải. Chạy: python -I tools/kb_graph.py model --download")
        with helpers.TempVault() as v:
            root = vault_copy(v)
            code, out, err = run(["build", "--apply"], vault=root, embedder_factory=factory)
            self.assertEqual(code, 3)
            self.assertIn("model --download", err)
            self.assertFalse(kb_graph.db_path(root).exists())

    def test_embedding_failure_keeps_old_db(self):
        class Boom(helpers.FakeEmbedder):
            def embed(self, texts, kind="passage"):
                raise RuntimeError("hết bộ nhớ")
        with helpers.TempVault() as v:
            root = vault_copy(v)
            run(["build", "--apply", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: helpers.FakeEmbedder())
            before = helpers.tree_sha(root / "tools")
            p = root / "silver/alpha/doc-a.md"
            p.write_text(p.read_text(encoding="utf-8").replace("Cách bắt đầu", "Cách khởi động"),
                         encoding="utf-8", newline="\n")
            with self.assertRaises(RuntimeError):
                run(["build", "--apply", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: Boom())
            self.assertEqual(helpers.tree_sha(root / "tools"), before)

    def test_build_never_writes_outside_cache(self):  # FR-006
        with helpers.TempVault() as v:
            root = vault_copy(v)
            before = {k: s for k, s in helpers.tree_sha(root).items()}
            run(["build", "--apply", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: helpers.FakeEmbedder())
            after = helpers.tree_sha(root)
            new = {k for k in after if k not in before}
            self.assertEqual(new, {"tools/_cache/kbgraph/kbgraph.db"})
            self.assertTrue(all(after[k] == before[k] for k in before))


class TestQuery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tv = helpers.TempVault()
        cls.v = cls._tv.__enter__()
        cls.root = vault_copy(cls.v)
        cls.emb = helpers.FakeEmbedder()
        code, _, err = run(["build", "--apply", "--hub-degree", "3"], vault=cls.root, embedder_factory=lambda m: cls.emb)
        assert code == 0, err

    @classmethod
    def tearDownClass(cls):
        cls._tv.__exit__(None, None, None)

    def q(self, *extra, question="định nghĩa thuật ngữ X là gì"):
        return run(["query", question, "--param", "min_cos=0.1", *extra], vault=self.root,
                   embedder_factory=lambda m: self.emb)

    def test_missing_db_exit_3(self):
        with helpers.TempVault() as v:
            code, _, err = run(["query", "xin chào"], vault=v.root, embedder_factory=lambda m: self.emb)
        self.assertEqual(code, 3)
        self.assertIn("build --apply", err)

    def test_json_has_result_fields(self):
        code, out, err = self.q("--json", "--seeds", "1", "--depth", "1")
        self.assertEqual(code, 0, err)
        data = json.loads(out)
        for k in ("status", "question", "params", "model", "seeds", "hits", "stale", "notes"):
            self.assertIn(k, data)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["hits"][0]["section"], "alpha/intro#Định nghĩa")
        for k in ("score", "rrf", "ppr", "path", "cites", "text", "truncated", "text_chars", "is_seed"):
            self.assertIn(k, data["hits"][0])

    def test_text_output_lists_path_and_content(self):
        code, out, _ = self.q("--seeds", "1", "--depth", "1")
        self.assertEqual(code, 0)
        self.assertIn("alpha/intro#Định nghĩa  (điểm vào)", out)
        self.assertIn("DETAILS", out)
        self.assertIn("--- nội dung ---", out)
        self.assertIn("Thuật ngữ X là đơn vị xử lý nhỏ nhất.", out)

    def test_param_override_applied_and_echoed(self):
        _, out, _ = self.q("--json", "--param", "blend_ppr=0.1", "--param", "neighbor_sections=1")
        data = json.loads(out)
        self.assertEqual(data["params"]["blend_ppr"], 0.1)
        self.assertEqual(data["params"]["neighbor_sections"], 1)

    def test_bad_param_exit_2(self):
        for extra in (["--param", "nope=1"], ["--param", "blend_ppr=abc"], ["--param", "no_equals"],
                      ["--param", "blend_ppr=5"], ["--seeds", "0"], ["--depth", "9"]):
            code, _, err = self.q(*extra)
            self.assertEqual(code, 2, extra)
            self.assertIn("Lỗi", err)

    def test_bad_kind_exit_2(self):
        code, _, _ = self.q("--kind", "bogus")
        self.assertEqual(code, 2)

    def test_bad_strategy_exit_2(self):
        code, _, _ = self.q("--strategy", "bogus")
        self.assertEqual(code, 2)

    def test_global_strategy_exit_0(self):
        code, out, _ = self.q("--strategy", "global")
        self.assertEqual(code, 0)
        self.assertIn("global", out)

    def test_no_entry_point_exit_0(self):
        code, out, _ = run(["query", "zzzz qqqq", "--param", "min_cos=0.99"], vault=self.root,
                           embedder_factory=lambda m: self.emb)
        self.assertEqual(code, 0)
        self.assertIn("no_entry_point", out)

    def test_missing_embedder_exit_3(self):
        def factory(model):
            raise embed.EmbedderUnavailable("thiếu thư viện. Chạy: pip install -r tools/requirements-kbgraph.txt")
        code, _, err = run(["query", "xin chào"], vault=self.root, embedder_factory=factory)
        self.assertEqual(code, 3)
        self.assertIn("pip install", err)

    def test_stale_warning_on_stderr(self):
        with helpers.TempVault() as v:
            root = vault_copy(v)
            run(["build", "--apply", "--hub-degree", "3"], vault=root, embedder_factory=lambda m: self.emb)
            p = root / "gold/alpha/guide.md"
            p.write_text(p.read_text(encoding="utf-8").replace("updated: 2026-12-02", "updated: 2026-12-19"),
                         encoding="utf-8", newline="\n")
            code, out, err = run(["query", "định nghĩa thuật ngữ X", "--param", "min_cos=0.1"], vault=root,
                                 embedder_factory=lambda m: self.emb)
        self.assertEqual(code, 0)
        self.assertIn("graph cũ hơn gold", err)
        self.assertIn("alpha/guide", err)

    def test_query_writes_nothing(self):  # FR-006
        before = helpers.tree_sha(self.root)
        self.q("--depth", "2", "--include-hubs")
        self.assertEqual(helpers.tree_sha(self.root), before)


class TestArgs(unittest.TestCase):
    def test_unknown_command_exit_2(self):
        code, _, _ = run(["bogus"])
        self.assertEqual(code, 2)

    def test_no_command_exit_2(self):
        code, _, _ = run([])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
