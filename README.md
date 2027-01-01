# ai-literacy-evidence

Which educational technologies improve learning, and how much of the reported effect of tools that teach
AI is real? An open project by MV2 of Munim, Inc. Made with AI agents working in his name; no human expert
has checked it yet. Code Apache-2.0; text and data CC BY 4.0.

## What is here

- [EDTECH-EVIDENCE-2027-01.md](EDTECH-EVIDENCE-2027-01.md): a January 2027 evaluation of educational
  technologies against the strongest controlled trials (AI tutors with and without guardrails,
  instructor-designed tools, supervised programmes, tools that teach AI), judged by tests students take
  without the tool, with four proposed tools and methods and how each could be tested.
- [ASSESSMENT.md](ASSESSMENT.md): a December 2026 evidence assessment of tools that teach AI (Experience
  AI, Day of AI, Code.org/CodeAI, AI4GA, Elements of AI, Transformer Explainer, LearningML, Teachable
  Machine and others), covering learning outcomes and engagement, with the design behind each result.
- [PLAN-1.md](PLAN-1.md): a pre-registered test of whether the large pooled effect of AI-literacy teaching
  (g = 0.84-0.89 in two 2026 meta-analyses) holds up when single-group pre-post studies are separated from
  controlled ones and small-study bias is corrected. Four hypotheses (H1-H4), fixed before any coding.
- `studies.csv` and [CODING-LOG.md](CODING-LOG.md): the studies coded so far under PLAN-1, with the source
  numbers behind every effect size.
- [SEARCHES.md](SEARCHES.md): the searches behind the assessment and the plan.
- `meta.py`: DerSimonian-Laird random-effects pooling, subgroup Q, Egger test, PET-PEESE and a sign test,
  using only the Python standard library. `test_meta.py` checks it against hand-worked values;
  `test_studies.py` recomputes every coded effect size from the source numbers.

## Status

Coding in progress: 7 rows from 6 studies (5 controlled rows, 2 pre-post). PLAN-1 tests a hypothesis only
once each design group has at least 10 studies, so **there is no result yet**. `RESULTS-1.md` will be
added when the analysis runs.

## Run

    python -m unittest -v test_meta test_studies
    python meta.py --studies studies.csv --out-dir out
