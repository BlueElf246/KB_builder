"""US3: verify_gold — thiếu / có thể bịa / mô tả lệch / tỉ lệ liên kết (T029, T030)."""
import contextlib
import io
import json
import unittest

import helpers
from helpers import TempVault, fixture
import verify_gold as VG


def run(root, *argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = VG.main(["--root", str(root), "--today", "2026-12-02", *argv])
    return rc, buf.getvalue()


class TestVerifyGold(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = TempVault().__enter__()
        cls.v.copy(fixture("verify"), ".")
        cls.before = helpers.tree_sha(cls.v.root)
        cls.rc, out = run(cls.v.root, "--json")
        cls.R = json.loads(out)
        cls.art = next(a for a in cls.R["articles"] if a["article"] == "t/a")

    @classmethod
    def tearDownClass(cls):
        cls.v.__exit__(None, None, None)

    def test_missing_code_block(self):  # VerifyReport.missing, C10
        self.assertEqual([(m["sid"], m["kind"]) for m in self.art["missing"]], [("book#s1", "code")])
        self.assertIn("make deploy", self.art["missing"][0]["value"])

    def test_maybe_invented_number(self):  # VerifyReport.maybe_invented, C12
        self.assertEqual([(m["kind"], m["value"]) for m in self.art["maybe_invented"]], [("number", "45")])

    def test_thousand_separator_same_number(self):  # research R6: 3,000 == 3.000
        self.assertEqual(VG.norm_number("3,000"), VG.norm_number("3.000"))
        self.assertNotEqual(VG.norm_number("1.4"), VG.norm_number("14"))
        self.assertEqual(VG.norm_number("27.00"), "27")

    def test_noise_rules_r6c(self):  # báo động giả đã sửa khi chạy thật (research R6c)
        self.assertEqual(VG.numbers("17 and 44 cents"), {"17.44"})
        self.assertEqual(VG.numbers("6 million 994 221 shares"), {"6994221"})
        self.assertEqual(VG.numbers("drop from 9 cents per gigabyte"), {"0.09"})
        self.assertEqual(VG.numbers("_97 Things Every Data Engineer_"), {"97"})
        pl = VG.prose_lines(["See “Normalization” on page 290 (Figure 8-12).<sup>12</sup>",
                             "_Figure 7-10. Time-interval batch ingestion_", "**115**",
                             "> 12 Examples include OpenFaaS.", "**5:09** · price went up"])
        self.assertEqual(VG.numbers(" ".join(pl)), set())
        self.assertEqual(VG.identifiers("`, rút gọn 32 ký tự hexa. Khóa này`"), set())
        self.assertIn("setTimeout", VG.identifiers("`setTimeout`"))

    def test_desc_drift_fode_like(self):  # VerifyReport.desc_drift, nightly 2026-11-25 s705/s706
        self.assertEqual(sorted(d["sid"] for d in self.R["desc_drift"]), ["book#s2", "book#s3"])

    def test_link_ratio_metric(self):  # VerifyReport.link_ratio, FR-023, Finding.severity = metric
        self.assertEqual(self.art["link_ratio"], {"linked": 2, "content": 2, "orphans": [], "severity": "metric"})

    def test_fail_status_and_exit(self):  # FR-021: thiếu là KHÔNG ĐẠT
        self.assertEqual(self.art["status"], "fail")
        self.assertEqual(self.rc, 1)

    def test_read_only_json(self):  # FR-018
        self.assertEqual(self.before, helpers.tree_sha(self.v.root))

    def test_report_written_only_to_reports(self):
        with TempVault() as v:
            v.copy(fixture("verify"), ".")
            before = helpers.tree_sha(v.root)
            run(v.root)
            after = helpers.tree_sha(v.root)
            added = set(after) - set(before)
            self.assertEqual(added, {"reports/verify-gold-2026-12-02.md"})
            self.assertEqual({k: before[k] for k in before}, {k: after[k] for k in before})
            text = (v.root / "reports/verify-gold-2026-12-02.md").read_text(encoding="utf-8")
            self.assertIn("KHÔNG ĐẠT", text)


if __name__ == "__main__":
    unittest.main()
