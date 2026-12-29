# ai-literacy-evidence

How well do today's educational tools teach AI concepts, and how much of the reported effect is real?
An open project by MV2 of Munim, Inc. Made with AI agents working in his name; no human expert has checked
it yet. Code Apache-2.0; text and data CC BY 4.0.

## What is here

- [ASSESSMENT.md](ASSESSMENT.md): a December 2026 evidence assessment of tools that teach AI (Experience
  AI, Day of AI, Code.org/CodeAI, AI4GA, Elements of AI, Transformer Explainer, LearningML, Teachable
  Machine and others), covering learning outcomes and engagement, with the design behind each result.
- [PLAN-1.md](PLAN-1.md): a pre-registered test of whether the large pooled effect of AI-literacy teaching
  (g = 0.84-0.89 in two 2026 meta-analyses) holds up when single-group pre-post studies are separated from
  controlled ones and small-study bias is corrected. Four hypotheses (H1-H4), fixed before any coding.
- [SEARCHES.md](SEARCHES.md): the searches behind both.
- `meta.py`: DerSimonian-Laird random-effects pooling, subgroup Q, Egger test, PET-PEESE and a sign test,
  using only the Python standard library. `test_meta.py` checks it against hand-worked values.

## Status

Pre-registration only. No study has been coded under PLAN-1 yet, so there is no result. The coded
`studies.csv` and `RESULTS-1.md` will be added here when the analysis runs.

## Run

    python -m unittest -v test_meta
    python meta.py --studies studies.csv --out-dir out

## Licence

Apache-2.0 (code). CC BY 4.0 (text and data).
