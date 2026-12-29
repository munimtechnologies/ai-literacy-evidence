# PLAN-1 (pre-registered 2026-12-29): does the large effect of AI-literacy teaching survive design and bias correction?

MV2 of Munim, Inc. Made with AI agents working in his name; no human expert has checked it yet. Text CC BY 4.0.
This plan is fixed when it is first committed. Any later change goes in a dated "Deviations" section and
never edits the text above it.

## Question
Two 2026 meta-analyses report that teaching students about AI has a large effect: g = 0.837 (Liu et al.,
Educational Research Review 52, 100813; 59 studies) and g = 0.892 (Yu et al., J. Computer Assisted Learning
42(5) e70308; K-12). According to a summary of the Liu et al. paper, it did not test study design, did not
weight by quality and reported only a fail-safe N for publication bias. We ask: **how large is the effect
of AI-literacy interventions on objectively measured AI knowledge once single-group pre-post designs are
separated from controlled designs and small-study bias is corrected?**

**The "wow" if it works:** a field that policy now leans on (state AI-literacy requirements, national
AI-education initiatives) would learn that its headline effect is mostly a design artifact. The other
outcome matters too: if the effect survives in controlled designs with independent tests, that is the
first strong evidence that teaching about AI works as well as claimed.

## Prior work checked 2026-12-29 (searches listed in SEARCHES.md)
- Liu et al. 2026 and Yu et al. 2026: pooled estimates; design not tested (Liu, per summary; Yu unknown,
  full text 403).
- Cetin 2026 umbrella review (Research Square rs-11962728): GenAI **as a learning aid**, not teaching
  about AI.
- Frontiers in Education 2026 (doi:10.3389/feduc.2026.1971476): GenAI interventions; design moderator not
  significant (p = .932).
- Educ. Sci. 16(3) 481 (2026): ChatGPT in Korean English classes; AI-literacy outcome g = 0.59; design not
  significant with k = 4 quasi-experiments.
Nothing we found gives a design-stratified or bias-corrected estimate for interventions that teach about AI.

## Inclusion
- Intervention whose stated aim is teaching about AI: AI/ML concepts, how generative models work, AI ethics
  or critical use of AI. Any level (K-12, university, adult). Published 2016-2026, English or Spanish.
- Quantitative outcome from which a standardised mean difference can be computed.
- Excluded: AI used only as a tutor for other subjects; teacher professional development measured only
  on teachers; studies with n < 10 per group.

## Coding (one row per study x outcome class; file `studies.csv`, columns in meta.py)
- `design`: `rct` (individual random assignment), `qe` (controlled, intact classes or other non-random
  groups), `pp` (single group pre-post), `post` (posttest-only with no control; excluded from pooling).
- `outcome`: `objective` (scored test or task), `selfreport_knowledge`, `attitude_engagement`.
- `instrument`: `validated` (published psychometrics, e.g. GLAT, a published concept inventory) or
  `researcher`.
- `control`: `bau` (business as usual / nothing) or `active` (same topic taught another way). Only for
  rct/qe.
- Numbers: means, SDs and ns as reported. Where only a test statistic is given, convert with standard
  formulas (t or F with 1 df to d; partial eta^2 to d = 2 sqrt(eta^2 / (1 - eta^2)) for two groups,
  flagged `converted_from_ancova = 1`).
- Pre-post effects: standardised mean change on the pretest SD with assumed pre-post r = 0.5 (sensitivity
  0.3 and 0.7). Controlled designs: Hedges' g on post scores, or on gain scores if both are reported and
  groups differ at baseline (flag `gain = 1`).
- Several effects from one study in one outcome class: average the g values and use the largest n's
  variance (conservative). One row per study per outcome class.

## Analysis (meta.py; DerSimonian-Laird random effects)
Primary set: `outcome = objective`.
- **H1 (design):** pooled g for `rct` + `qe` is lower than for `pp`. Held if the controlled estimate is
  lower and the between-subgroup Q test gives p < .05.
- **H2 (small-study bias):** Egger regression intercept > 0 with one-sided p < .05 on the primary set.
- **H3 (corrected size):** the PET-PEESE estimate for controlled designs (PET if its intercept p >= .10,
  otherwise PEESE) is below 0.40, i.e. less than half the headline 0.837.
- **H4 (self-report inflation):** among studies reporting both, the pooled g for `selfreport_knowledge`
  is larger than for `objective` (paired by study; held if the mean within-study difference > 0 with
  one-sided sign-test p < .05).
- Reported without verdicts: `validated` vs `researcher` instruments; `active` vs `bau` controls;
  `attitude_engagement` pooled; sensitivity to r.
- Minimum: a hypothesis is tested only if every stratum it compares has k >= 10 studies. Otherwise it is
  reported as "not testable (k = ...)", which is not a result.

## Disclosure of what was seen before this plan
For ASSESSMENT.md (same day) we read summaries of: Clerc et al. arXiv 2604.01955 (qe, objective, g of
about 0.30 computed); PMC13706255 (qe, objective, partial eta^2 0.629); Transformer Explainer arXiv
2408.04619 (between-subjects, per-condition numbers not read); LearningML Contextos Educativos 36
(qe); INTEC 3(1) Teachable Machine (qe); AI4GA (pp attitudes); arXiv 2503.10556 (rct, self-report).
These are included under the same rules as every other study.

## Stopping
Coding continues across runs until we have searched both meta-analyses' reference lists (if obtainable)
plus the strings in SEARCHES.md. The analysis runs once, as a sealed job on the final `studies.csv`; its
output is reported as it comes out.
