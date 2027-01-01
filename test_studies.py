# SPDX-License-Identifier: Apache-2.0
# Copyright 2027 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""Checks studies.csv for PLAN-1: every g and v is recomputed from the numbers the source reports."""
import csv
import math
import os
import unittest

import meta

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = os.path.join(HERE, "studies.csv")

DESIGNS = {"rct", "qe", "pp", "post"}
OUTCOMES = {"objective", "selfreport_knowledge", "attitude_engagement"}
INSTRUMENTS = {"validated", "researcher"}
METHODS = {"g_independent", "g_prepost", "d_reported"}


def read_rows():
    with open(STUDIES, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def recompute(r):
    m = r["method"]
    if m == "g_independent":
        return meta.g_independent(float(r["m1"]), float(r["s1"]), int(r["n1"]),
                                  float(r["m2"]), float(r["s2"]), int(r["n2"]))
    if m == "g_prepost":
        # m1/s1 = pretest mean/SD, m2 = posttest mean, n1 = n with both tests; r = 0.5 (PLAN-1)
        return meta.g_prepost(float(r["m1"]), float(r["m2"]), float(r["s1"]), int(r["n1"]), r=0.5)
    if m == "d_reported":
        d = float(r["d_reported"])
        n1, n2 = int(r["n1"]), int(r["n2"])
        j = meta.hedges_j(n1 + n2 - 2)
        vd = (n1 + n2) / (n1 * n2) + d ** 2 / (2.0 * (n1 + n2))
        return j * d, j * j * vd
    raise ValueError(m)


class TestStudies(unittest.TestCase):
    def test_columns_and_codes(self):
        rows = read_rows()
        self.assertGreater(len(rows), 0)
        for r in rows:
            self.assertIn(r["design"], DESIGNS, r["study_id"])
            self.assertIn(r["outcome"], OUTCOMES, r["study_id"])
            self.assertIn(r["instrument"], INSTRUMENTS, r["study_id"])
            self.assertIn(r["method"], METHODS, r["study_id"])
            self.assertTrue(r["source_url"].startswith("https://"), r["study_id"])
            if r["design"] == "pp":
                self.assertEqual(r["control"], "", r["study_id"])

    def test_one_row_per_study_and_outcome(self):
        keys = [(r["study_id"], r["outcome"]) for r in read_rows()]
        self.assertEqual(len(keys), len(set(keys)))

    def test_g_and_v_recompute(self):
        for r in read_rows():
            g, v = recompute(r)
            self.assertAlmostEqual(g, float(r["g"]), delta=5e-4, msg=r["study_id"])
            self.assertAlmostEqual(v, float(r["v"]), delta=1e-4, msg=r["study_id"])

    def test_hand_values(self):
        # Clerc et al.: 11.38 (3.87, 76) vs 10.29 (3.04, 40); pooled SD 3.6076, d 0.3021, J 0.99341
        g, v = meta.g_independent(11.38, 3.87, 76, 10.29, 3.04, 40)
        self.assertAlmostEqual(g, 0.3001, delta=2e-4)
        self.assertAlmostEqual(v, 0.03804, delta=2e-5)
        # Gouda et al.: (30.33 - 15.01) / 4.72 = 3.2458, J(999) = 0.99925
        g, v = meta.g_prepost(15.01, 30.33, 4.72, 1000, r=0.5)
        self.assertAlmostEqual(g, 3.2433, delta=2e-4)
        self.assertAlmostEqual(v, 0.006258, delta=2e-6)

    def test_no_verdict_yet(self):
        # PLAN-1 tests a hypothesis only when each stratum has k >= 10; this file is below that.
        res = meta.analyze(meta.load(STUDIES))
        for h in ("H1", "H2", "H3", "H4"):
            self.assertTrue(res[h]["verdict"].startswith("not testable"), h)
        self.assertTrue(math.isfinite(res["descriptive"]["design=qe"]["mu"]))


if __name__ == "__main__":
    unittest.main()
