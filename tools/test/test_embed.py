import subprocess
import sys
import unittest
from unittest import mock

import helpers
from kblib import embed


class FakeArr(list):
    def tolist(self):
        return list(self)


class FakeTextEmbedding:
    """Thay fastembed.TextEmbedding: ghi lại văn bản nhận được, không cần model."""
    instances = []
    fail = None

    def __init__(self, model_name, cache_dir=None, local_files_only=False, **kw):
        if FakeTextEmbedding.fail:
            raise FakeTextEmbedding.fail
        self.model_name, self.cache_dir, self.local_files_only = model_name, cache_dir, local_files_only
        self.seen = []
        FakeTextEmbedding.instances.append(self)

    @classmethod
    def get_embedding_size(cls, model):
        if model == "unknown/model":
            raise ValueError("not supported")
        return 3

    @classmethod
    def list_supported_models(cls):
        return [{"model": m, "dim": 3} for m in (embed.DEFAULT_MODEL, "intfloat/multilingual-e5-large",
                                                 "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")]

    def embed(self, docs):
        self.seen.extend(docs)
        return [FakeArr([1.0, 2.0, 3.0]) for _ in docs]


class FakeFastembedModule:
    TextEmbedding = FakeTextEmbedding


class TestVectors(unittest.TestCase):
    def test_pack_roundtrip_float32(self):
        v = [0.5, -1.25, 3.0, 0.0]
        self.assertEqual(embed.unpack(embed.pack(v)), v)
        self.assertEqual(len(embed.pack(v)), 16)

    def test_cosine(self):
        self.assertAlmostEqual(embed.cosine([1, 0], [1, 0]), 1.0)
        self.assertAlmostEqual(embed.cosine([1, 0], [0, 1]), 0.0)
        self.assertAlmostEqual(embed.cosine([1, 1], [2, 2]), 1.0)
        self.assertAlmostEqual(embed.cosine([1, 0], [-1, 0]), -1.0)

    def test_cosine_zero_vector(self):
        self.assertEqual(embed.cosine([0, 0], [1, 1]), 0.0)


class TestNoEagerImport(unittest.TestCase):
    def test_importing_embed_does_not_import_fastembed(self):
        code = ("import sys; sys.path.insert(0, %r); import kblib.embed; "
                "print('fastembed' in sys.modules)" % str(helpers.TOOLS))
        out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.stdout.strip(), "False", out.stderr)


class TestGetEmbedder(unittest.TestCase):
    def setUp(self):
        FakeTextEmbedding.instances = []
        FakeTextEmbedding.fail = None

    def test_missing_library_names_install_command(self):
        with mock.patch.object(embed, "_import_fastembed", side_effect=ImportError("no")):
            with self.assertRaises(embed.EmbedderUnavailable) as cm:
                embed.get_embedder()
        self.assertIn("--with-requirements tools/requirements-kbgraph.txt", str(cm.exception))

    def test_model_not_downloaded_names_download_command(self):
        FakeTextEmbedding.fail = RuntimeError("Could not find the model on disk")
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            with self.assertRaises(embed.EmbedderUnavailable) as cm:
                embed.get_embedder()
        self.assertIn("kb_graph.py model --download", str(cm.exception))

    def test_not_downloaded_valueerror_is_reported_as_not_downloaded(self):
        # Lỗi thật 2026-12-08 (fastembed 0.9.1): model chưa tải thì TextEmbedding ném ValueError
        # "Could not load model ... from any source" và bị báo nhầm là "không hỗ trợ model".
        FakeTextEmbedding.fail = ValueError("Could not load model x from any source.")
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            with self.assertRaises(embed.EmbedderUnavailable) as cm:
                embed.get_embedder()
        self.assertIn("kb_graph.py model --download", str(cm.exception))
        self.assertNotIn("không hỗ trợ", str(cm.exception))

    def test_unsupported_model(self):
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            with self.assertRaises(embed.EmbedderUnavailable) as cm:
                embed.get_embedder("unknown/model")
        self.assertIn("không hỗ trợ", str(cm.exception))

    def test_loads_local_files_only_with_explicit_cache_dir(self):
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            e = embed.get_embedder()
        te = FakeTextEmbedding.instances[0]
        self.assertTrue(te.local_files_only)
        self.assertEqual(te.cache_dir, embed.cache_dir())
        self.assertEqual((e.name, e.dim), (embed.DEFAULT_MODEL, 3))

    def test_cache_dir_env_override_and_default(self):
        with mock.patch.dict("os.environ", {"FASTEMBED_CACHE_PATH": "/x/y"}):
            self.assertEqual(embed.cache_dir(), "/x/y")
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertTrue(embed.cache_dir().endswith("kbgraph/models") or embed.cache_dir().endswith("kbgraph\\models"))

    def test_e5_prefix_only_for_e5_models(self):
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            e5 = embed.get_embedder("intfloat/multilingual-e5-large")
            mini = embed.get_embedder("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        e5.embed(["xin chào"], "query")
        e5.embed(["tài liệu"], "passage")
        mini.embed(["xin chào"], "query")
        self.assertEqual(FakeTextEmbedding.instances[0].seen, ["query: xin chào", "passage: tài liệu"])
        self.assertEqual(FakeTextEmbedding.instances[1].seen, ["xin chào"])

    def test_embed_rejects_bad_kind(self):
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            e = embed.get_embedder()
        with self.assertRaises(ValueError):
            e.embed(["x"], "document")

    def test_download_model_is_the_only_non_local_path(self):
        with mock.patch.object(embed, "_import_fastembed", return_value=FakeFastembedModule):
            dim = embed.download_model()
        self.assertEqual(dim, 3)
        self.assertFalse(FakeTextEmbedding.instances[0].local_files_only)


if __name__ == "__main__":
    unittest.main()
