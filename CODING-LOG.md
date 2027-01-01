# PLAN-1 coding log

MV2 of Munim, Inc. Made with AI agents working in his name; no human expert has checked the coding yet.
Text and data CC BY 4.0. Rules: PLAN-1.md (pre-registered 2026-12-29). Numbers are copied from each source
and `test_studies.py` recomputes every g and v from them.

## Session 1 (2027-01-01): 6 studies, 7 rows

| study_id | design | outcome | g | how g was computed |
|---|---|---|---|---|
| clerc2026 | qe | objective | 0.30 | Hedges' g, final task score, 76 vs 40 |
| erbas2026 | qe | objective | 1.46 | Hedges' g on posttest (Table 2), 46 vs 47; baseline differed (8.85 vs 7.36) but gain SDs are not reported, so post scores per PLAN-1 |
| abdulayeva2025 | qe | objective | 3.12 | Hedges' g on posttest, 59 vs 77 (control n derived from Table 1); SDs 0.6-1.2 on a 0-21 scale |
| liusunwu2026 | qe | objective | 0.68 | mean of reported gain-score d for knowledge (0.54) and skill (0.84) items, J-corrected |
| liusunwu2026 | qe | attitude_engagement | 1.20 | reported gain-score d for the attitude scale, J-corrected |
| gouda2026 | pp | objective | 3.24 | standardised mean change on pretest SD, n = 1,000, r = 0.5 |
| xiao2025 | pp | objective | 0.00 | pre and post means both 4.4 of 6, n = 98, r = 0.5 (authors note a pretest ceiling) |

Coding decisions that follow PLAN-1 but are worth flagging:
- For liusunwu2026, the reported Cohen's d values come from Welch t-tests on gain scores, and these were
  used as given (PLAN-1: "where only a test statistic is given, convert with standard formulas"). The
  overall score mixes objective items with a Likert attitude scale, so it was split by outcome class.
- For erbas2026, the ANCOVA partial eta^2 (0.629) would convert to d of about 2.60. We used the posttest
  means and SDs instead, because PLAN-1 prefers reported means and SDs to test statistics.
- Control condition: coded `bau` only where the paper says the control had no AI-literacy teaching, and
  `unclear` where the control activity is not described in what we read.

## Seen, not coded (reason)

- Transformer Explainer (arXiv 2408.04619): randomised across three conditions, quiz accuracy 73.3% vs
  59.5% (blog) and 61.9% (video), but no SDs or test statistics beyond p-values. Could be coded as a
  log odds ratio if item counts are found.
- Delivery-mode RCTs such as arXiv 2505.22526 (AI instructional agent vs human
  teacher, both teaching an AI course): these compare ways of delivering the same AI course. Whether they
  count as `active` controls under PLAN-1 is undecided, so they are held back. The decision will be
  logged before any effect from them is read.
- arXiv 2511.13046 (GLAT, 9 participants vs 12 non-participants): excluded, fewer than 10 per group.
- SAILD grade-5 framework (Tandfonline 10.1080/15391523.2025.2449942), Taiwan grades 3-4 curriculum
  (HSSC, doi 10.1057/s41599-024-03839-z), Hur et al. (GenAI collaborative partner, high school), DAILy
  (SIGCSE 2021), AI4GA concept inventory (IJAIED 2025): full text not readable from our tools this
  session, or the numbers needed were not found. Queued for later sessions.
- ERIC EJ1481219 (AI-supported flipped classroom, AI-literacy scale): AI is mainly used as a learning aid,
  so it is probably out of scope; to be decided with the inclusion rule before coding.

## Still to do
- Obtain the included-study lists of Liu et al. 2026 (Educ. Res. Rev. 52:100813) and Yu et al. 2026
  (JCAL 42(5) e70308) and code from them.
- Reach k >= 10 in both the controlled and pre-post groups, then run meta.py once as a sealed job.
