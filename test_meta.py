# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""Unit tests for meta.py. Expected values were worked out by hand (see comments)."""
import csv
import math
import os
import tempfile
import unittest

import meta


class EffectSizes(unittest.TestCase):
    def test_clerc_final_scores(self):
        # Clerc et al. arXiv 2604.01955: 11.38 (3.87, n 76) vs 10.29 (3.04, n 40).
        # pooled SD = sqrt((75*3.87^2 + 39*3.04^2)/114) = 3.6076; d = 0.3021; J = 1 - 3/455; g = 0.3001
        g, v = meta.g_independent(11.38, 3.87, 76, 10.29, 3.04, 40)
        self.assertAlmostEqual(g, 0.300, places=2)
        self.assertAlmostEqual(v, 0.0380, places=3)

    def test_prepost(self):
        # d = 2/4 = 0.5; var(d) = 2*0.5/20 + 0.25/40 = 0.05625; J(19) = 0.96 -> g 0.48, v 0.05184
        g, v = meta.g_prepost(10.0, 12.0, 4.0, 20, r=0.5)
        self.assertAlmostEqual(g, 0.48, places=9)
        self.assertAlmostEqual(v, 0.05184, places=9)

    def test_partial_eta2(self):
        # PMC13706255 partial eta^2 0.629 -> d = 2*sqrt(0.629/0.371) = 2.604
        self.assertAlmostEqual(meta.d_from_partial_eta2(0.629), 2.604, places=2)


class Distributions(unittest.TestCase):
    def test_t_sf(self):
        self.assertAlmostEqual(meta.t_sf(0.0, 7), 0.5, places=12)
        self.assertAlmostEqual(meta.t_sf(1.0, 1), 0.25, places=9)        # Cauchy
        self.assertAlmostEqual(meta.t_sf(2.0, 2), 0.5 * (1 - 2 / math.sqrt(6)), places=9)
        self.assertAlmostEqual(meta.t_sf(-2.0, 2), 1 - 0.5 * (1 - 2 / math.sqrt(6)), places=9)

    def test_chi2_sf(self):
        self.assertAlmostEqual(meta.chi2_sf(0.5, 1), math.erfc(0.5), places=12)
        self.assertAlmostEqual(meta.chi2_sf(3.0, 2), math.exp(-1.5), places=12)
        # df 4: sf = exp(-x/2) (1 + x/2); x = 3 -> 0.5578254
        self.assertAlmostEqual(meta.chi2_sf(3.0, 4), math.exp(-1.5) * 2.5, places=9)


class Pooling(unittest.TestCase):
    def test_no_heterogeneity(self):
        r = meta.random_effects([0.0, 1.0], [1.0, 1.0])
        self.assertAlmostEqual(r["mu"], 0.5)
        self.assertAlmostEqual(r["tau2"], 0.0)
        self.assertAlmostEqual(r["se"], math.sqrt(0.5))

    def test_heterogeneity(self):
        # w = 2, 2; Q = 4; C = 2; tau2 = 1.5; RE weights 0.5 each -> mu 1, se 1; I2 = 0.75
        r = meta.random_effects([0.0, 2.0], [0.5, 0.5])
        self.assertAlmostEqual(r["tau2"], 1.5)
        self.assertAlmostEqual(r["mu"], 1.0)
        self.assertAlmostEqual(r["se"], 1.0)
        self.assertAlmostEqual(r["i2"], 0.75)

    def test_subgroup_q(self):
        q = meta.subgroup_q([{"mu": 0.0, "se": 1.0}, {"mu": 1.0, "se": 1.0}])
        self.assertAlmostEqual(q["qb"], 0.5)
        self.assertAlmostEqual(q["p"], 0.4795, places=4)


class Regressions(unittest.TestCase):
    def test_wls_line(self):
        fit = meta.wls([1.0, 2.0, 3.0], [1.0, 3.0, 5.0], [1.0, 1.0, 1.0])
        self.assertAlmostEqual(fit["a"], -1.0)
        self.assertAlmostEqual(fit["b"], 2.0)

    def test_egger_exact(self):
        # g = se + 2 -> g/se = 1 + 2/se: intercept 1, slope 2
        se = [0.1, 0.2, 0.4, 0.5]
        e = meta.egger([s + 2.0 for s in se], [s * s for s in se])
        self.assertAlmostEqual(e["intercept"], 1.0)

    def test_pet_exact(self):
        se = [0.1, 0.2, 0.3]
        r = meta.pet_peese([0.1 + 2.0 * s for s in se], [s * s for s in se])
        self.assertAlmostEqual(r["pet"], 0.1)

    def test_sign_test(self):
        self.assertAlmostEqual(meta.sign_test_one_sided([1, 1, 1]), 0.125)
        self.assertAlmostEqual(meta.sign_test_one_sided([1, -1, 0, 1]), 0.5)  # 2 of 3 positive: 4/8


def _rows():
    rows = []
    for i in range(10):
        v = 0.04 if i % 2 == 0 else 0.09
        rows.append({"study_id": "c%d" % i, "design": "qe", "outcome": "objective",
                     "instrument": "researcher", "control": "bau", "g": 0.2, "v": v})
        rows.append({"study_id": "p%d" % i, "design": "pp", "outcome": "objective",
                     "instrument": "researcher", "control": "", "g": 1.0, "v": v})
    return rows


class Analysis(unittest.TestCase):
    def test_too_few(self):
        res = meta.analyze(_rows()[:3])
        for h in ("H1", "H2", "H3", "H4"):
            self.assertTrue(res[h]["verdict"].startswith("not testable"))

    def test_synthetic(self):
        res = meta.analyze(_rows())
        self.assertEqual(res["H1"]["verdict"], "held")
        self.assertAlmostEqual(res["H1"]["controlled"]["mu"], 0.2)
        self.assertAlmostEqual(res["H1"]["prepost"]["mu"], 1.0)
        self.assertEqual(res["H3"]["verdict"], "held")
        self.assertIn(res["H2"]["verdict"], ("held", "did not hold"))
        self.assertTrue(res["H4"]["verdict"].startswith("not testable"))

    def test_load_and_markdown(self):
        d = tempfile.mkdtemp()
        path = os.path.join(d, "studies.csv")
        cols = ["study_id", "tool", "design", "outcome", "instrument", "control", "g", "v", "source_url"]
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            for r in _rows():
                r = dict(r, tool="x", source_url="")
                w.writerow(r)
        md = meta.to_markdown(meta.analyze(meta.load(path)))
        self.assertIn("H1: held", md)
        self.assertIn("design=pp | 10 |", md)


if __name__ == "__main__":
    unittest.main()
