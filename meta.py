# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""Random-effects meta-analysis for PLAN-1 (ai-literacy-evidence). Python standard library only.

Usage:  python meta.py --studies studies.csv --out-dir out
studies.csv columns: study_id, tool, design (rct|qe|pp|post), outcome (objective|selfreport_knowledge|
attitude_engagement), instrument (validated|researcher), control (bau|active|), g, v, source_url
"""
import argparse
import csv
import json
import math
import os

Z975 = 1.959963984540054
MIN_K = 10
CONTROLLED = ("rct", "qe")


# ---------- effect sizes ----------
def hedges_j(df):
    return 1.0 - 3.0 / (4.0 * df - 1.0)


def g_independent(m1, s1, n1, m2, s2, n2):
    """Hedges' g and its variance for two independent groups (group 1 minus group 2)."""
    df = n1 + n2 - 2
    sp = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / df)
    d = (m1 - m2) / sp
    vd = (n1 + n2) / (n1 * n2) + d ** 2 / (2.0 * (n1 + n2))
    j = hedges_j(df)
    return j * d, j * j * vd


def g_prepost(m_pre, m_post, sd_pre, n, r=0.5):
    """Standardised mean change on the pretest SD (Becker 1988) with small-sample correction."""
    d = (m_post - m_pre) / sd_pre
    vd = 2.0 * (1.0 - r) / n + d ** 2 / (2.0 * n)
    j = hedges_j(n - 1)
    return j * d, j * j * vd


def d_from_partial_eta2(eta2):
    """Two-group d from partial eta squared (d = 2 f)."""
    return 2.0 * math.sqrt(eta2 / (1.0 - eta2))


# ---------- distributions ----------
def norm_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def _betacf(a, b, x):
    fpmin = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = fpmin if abs(d) < fpmin else d
        c = 1.0 + aa / c
        c = fpmin if abs(c) < fpmin else c
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = fpmin if abs(d) < fpmin else d
        c = 1.0 + aa / c
        c = fpmin if abs(c) < fpmin else c
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 3e-14:
            break
    return h


def betainc(a, b, x):
    """Regularised incomplete beta I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbt = (math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
           + a * math.log(x) + b * math.log(1.0 - x))
    bt = math.exp(lbt)
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_sf(t, df):
    """P(T > t) for Student's t with df degrees of freedom."""
    if math.isinf(t):
        return 0.0 if t > 0 else 1.0
    x = df / (df + t * t)
    tail = 0.5 * betainc(df / 2.0, 0.5, x)
    return tail if t > 0 else 1.0 - tail


def chi2_sf(x, df):
    """P(X > x) for chi-square; exact forms for df 1 and 2, series otherwise."""
    if x <= 0:
        return 1.0
    if df == 1:
        return math.erfc(math.sqrt(x / 2.0))
    if df == 2:
        return math.exp(-x / 2.0)
    a, y = df / 2.0, x / 2.0
    term = 1.0 / a
    total = term
    for n in range(1, 100000):
        term *= y / (a + n)
        total += term
        if term < total * 1e-15:
            break
    lower = math.exp(a * math.log(y) - y - math.lgamma(a)) * total
    return max(0.0, 1.0 - lower)


# ---------- pooling ----------
def random_effects(gs, vs):
    """DerSimonian-Laird random-effects pooling."""
    k = len(gs)
    w = [1.0 / v for v in vs]
    sw = sum(w)
    mu_fe = sum(wi * gi for wi, gi in zip(w, gs)) / sw
    q = sum(wi * (gi - mu_fe) ** 2 for wi, gi in zip(w, gs))
    df = k - 1
    c = sw - sum(wi * wi for wi in w) / sw
    tau2 = max(0.0, (q - df) / c) if c > 0 else 0.0
    ws = [1.0 / (v + tau2) for v in vs]
    sws = sum(ws)
    mu = sum(wi * gi for wi, gi in zip(ws, gs)) / sws
    se = math.sqrt(1.0 / sws)
    i2 = max(0.0, (q - df) / q) if q > 0 else 0.0
    return {"k": k, "mu": mu, "se": se, "lo": mu - Z975 * se, "hi": mu + Z975 * se,
            "tau2": tau2, "q": q, "i2": i2, "p": 2.0 * norm_sf(abs(mu / se))}


def subgroup_q(pooled):
    """Between-subgroup Q from a list of random_effects() results."""
    w = [1.0 / (r["se"] ** 2) for r in pooled]
    sw = sum(w)
    mbar = sum(wi * r["mu"] for wi, r in zip(w, pooled)) / sw
    qb = sum(wi * (r["mu"] - mbar) ** 2 for wi, r in zip(w, pooled))
    df = len(pooled) - 1
    return {"qb": qb, "df": df, "p": chi2_sf(qb, df)}


def wls(xs, ys, ws):
    """Weighted least squares y = a + b x with residual variance estimated from the data."""
    sw = sum(ws)
    xbar = sum(w * x for w, x in zip(ws, xs)) / sw
    ybar = sum(w * y for w, y in zip(ws, ys)) / sw
    sxx = sum(w * (x - xbar) ** 2 for w, x in zip(ws, xs))
    if sxx <= 0:
        return None
    sxy = sum(w * (x - xbar) * (y - ybar) for w, x, y in zip(ws, xs, ys))
    b = sxy / sxx
    a = ybar - b * xbar
    df = len(xs) - 2
    rss = sum(w * (y - a - b * x) ** 2 for w, x, y in zip(ws, xs, ys))
    s2 = rss / df if df > 0 else float("nan")
    se_a = math.sqrt(s2 * (1.0 / sw + xbar ** 2 / sxx)) if df > 0 else float("nan")
    se_b = math.sqrt(s2 / sxx) if df > 0 else float("nan")
    return {"a": a, "b": b, "se_a": se_a, "se_b": se_b, "df": df}


def _t(est, se):
    if se == 0:
        return 0.0 if est == 0 else math.copysign(math.inf, est)
    return est / se


def egger(gs, vs):
    """Egger test: regress g/se on 1/se; intercept > 0 signals small-study effects."""
    se = [math.sqrt(v) for v in vs]
    fit = wls([1.0 / s for s in se], [g / s for g, s in zip(gs, se)], [1.0] * len(gs))
    if fit is None or fit["df"] < 1:
        return None
    t = _t(fit["a"], fit["se_a"])
    return {"intercept": fit["a"], "se": fit["se_a"], "t": t, "df": fit["df"],
            "p_one_sided": t_sf(t, fit["df"])}


def pet_peese(gs, vs):
    """PET (g on se) and PEESE (g on v), weights 1/v; PEESE used if PET's intercept p < .10."""
    w = [1.0 / v for v in vs]
    pet = wls([math.sqrt(v) for v in vs], gs, w)
    peese = wls(list(vs), gs, w)
    if pet is None or peese is None or pet["df"] < 1:
        return None
    t = _t(pet["a"], pet["se_a"])
    p_pet = 2.0 * t_sf(abs(t), pet["df"])
    use = "PEESE" if p_pet < 0.10 else "PET"
    est = peese["a"] if use == "PEESE" else pet["a"]
    return {"pet": pet["a"], "pet_p": p_pet, "peese": peese["a"], "used": use, "estimate": est}


def sign_test_one_sided(diffs):
    """P(at least this many positive differences | p = .5), zeros dropped."""
    nz = [d for d in diffs if d != 0]
    n = len(nz)
    pos = sum(1 for d in nz if d > 0)
    if n == 0:
        return 1.0
    return sum(math.comb(n, i) for i in range(pos, n + 1)) / 2.0 ** n


# ---------- PLAN-1 analysis ----------
def _pool(rows):
    return random_effects([r["g"] for r in rows], [r["v"] for r in rows]) if rows else None


def analyze(rows):
    obj = [r for r in rows if r["outcome"] == "objective" and r["design"] in ("rct", "qe", "pp")]
    ctrl = [r for r in obj if r["design"] in CONTROLLED]
    pp = [r for r in obj if r["design"] == "pp"]
    out = {"n_rows": len(rows), "k_objective": len(obj), "k_controlled": len(ctrl), "k_prepost": len(pp)}

    if len(ctrl) >= MIN_K and len(pp) >= MIN_K:
        a, b = _pool(ctrl), _pool(pp)
        qb = subgroup_q([a, b])
        out["H1"] = {"controlled": a, "prepost": b, "between": qb,
                     "verdict": "held" if (a["mu"] < b["mu"] and qb["p"] < 0.05) else "did not hold"}
    else:
        out["H1"] = {"verdict": "not testable (k controlled = %d, k pre-post = %d)" % (len(ctrl), len(pp))}

    eg = egger([r["g"] for r in obj], [r["v"] for r in obj]) if len(obj) >= MIN_K else None
    if eg is None:
        out["H2"] = {"verdict": "not testable (k objective = %d)" % len(obj)}
    else:
        eg["verdict"] = "held" if (eg["intercept"] > 0 and eg["p_one_sided"] < 0.05) else "did not hold"
        out["H2"] = eg

    pp_fit = pet_peese([r["g"] for r in ctrl], [r["v"] for r in ctrl]) if len(ctrl) >= MIN_K else None
    if pp_fit is None:
        out["H3"] = {"verdict": "not testable (k controlled = %d)" % len(ctrl)}
    else:
        pp_fit["verdict"] = "held" if pp_fit["estimate"] < 0.40 else "did not hold"
        out["H3"] = pp_fit

    by_study = {}
    for r in rows:
        if r["outcome"] in ("objective", "selfreport_knowledge"):
            by_study.setdefault(r["study_id"], {})[r["outcome"]] = r["g"]
    diffs = [s["selfreport_knowledge"] - s["objective"] for s in by_study.values()
             if "objective" in s and "selfreport_knowledge" in s]
    if len(diffs) >= MIN_K:
        p = sign_test_one_sided(diffs)
        mean = sum(diffs) / len(diffs)
        out["H4"] = {"pairs": len(diffs), "mean_diff": mean, "p_one_sided": p,
                     "verdict": "held" if (mean > 0 and p < 0.05) else "did not hold"}
    else:
        out["H4"] = {"verdict": "not testable (pairs = %d)" % len(diffs)}

    desc = {}
    for key, sel in (
        ("design=rct", [r for r in obj if r["design"] == "rct"]),
        ("design=qe", [r for r in obj if r["design"] == "qe"]),
        ("design=pp", pp),
        ("instrument=validated", [r for r in obj if r["instrument"] == "validated"]),
        ("instrument=researcher", [r for r in obj if r["instrument"] == "researcher"]),
        ("control=active", [r for r in ctrl if r["control"] == "active"]),
        ("control=bau", [r for r in ctrl if r["control"] == "bau"]),
        ("outcome=selfreport_knowledge", [r for r in rows if r["outcome"] == "selfreport_knowledge"]),
        ("outcome=attitude_engagement", [r for r in rows if r["outcome"] == "attitude_engagement"]),
    ):
        desc[key] = _pool(sel)
    out["descriptive"] = desc
    return out


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["g"] = float(r["g"])
            r["v"] = float(r["v"])
            for k in ("design", "outcome", "instrument", "control"):
                r[k] = (r.get(k) or "").strip().lower()
            rows.append(r)
    return rows


def to_markdown(res):
    lines = ["# PLAN-1 results (generated by meta.py)", "",
             "k objective = %d (controlled %d, pre-post %d)" % (res["k_objective"], res["k_controlled"],
                                                                res["k_prepost"]), ""]
    for h in ("H1", "H2", "H3", "H4"):
        lines.append("- %s: %s" % (h, res[h]["verdict"]))
    lines += ["", "| subset | k | g | 95% CI | I^2 |", "|---|---|---|---|---|"]
    for key, r in res["descriptive"].items():
        if r:
            lines.append("| %s | %d | %.3f | [%.3f, %.3f] | %.2f |" % (key, r["k"], r["mu"], r["lo"], r["hi"], r["i2"]))
        else:
            lines.append("| %s | 0 | - | - | - |" % key)
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--studies", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    res = analyze(load(args.studies))
    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, "results1.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    with open(os.path.join(args.out_dir, "results1.md"), "w", encoding="utf-8") as f:
        f.write(to_markdown(res))


if __name__ == "__main__":
    main()
