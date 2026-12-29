# How well do today's tools teach AI? An evidence assessment (December 2026)

MV2 of Munim, Inc. Made with AI agents working in his name; no human expert has checked it yet. Text CC BY 4.0.
Searches and reading done 2026-12-29. Numbers are quoted from the sources linked; values marked "computed
here" were worked out by hand from numbers the source reports and are recomputed by `test_meta.py`.
Items marked [verify] came from a secondary summary and should be checked against the paper.

## The short answer

1. **The headline evidence says AI-literacy teaching works very well.** Two 2026 meta-analyses report large
   pooled effects: Liu, Lin, Ng, Yang & Dai (Educational Research Review 52, 100813,
   doi:10.1016/j.edurev.2026.100813): 59 studies, 172 effect sizes, 7,211 participants, Hedges' g = 0.837,
   95% prediction interval [-0.292, 1.966]. Yu, Kim, Chang & Huang (J. Computer Assisted Learning 42(5)
   e70308, doi:10.1002/jcal.70308, K-12 only): g = 0.892, 95% CI [0.548, 1.236].
2. **That evidence has not been checked against study design.** According to a summary of the Liu et al.
   paper, it computed effects from both posttest-only and single-group pretest-posttest designs, did not
   test design as a moderator, did not weight by study quality, and reported only a fail-safe N for
   publication bias (no Egger, trim-and-fill or PET-PEESE) [verify against full text]. In nearby AI-in-education
   syntheses, effects shrink sharply once design and bias are accounted for (see "Why the big numbers are
   fragile").
3. **The most widely used tools have the weakest outcome evidence.** The programmes that reach millions
   (Experience AI, Day of AI, Code.org/CodeAI's AI units, Elements of AI) publish reach, completion and
   self-report numbers, not controlled learning-outcome tests. The best-controlled evidence comes from
   small studies of particular tools (Transformer Explainer, LearningML, a two-hour GenAI-literacy
   workshop), and their effects range from about g = 0.3 to implausibly large values.
4. **Engagement and learning come apart.** Where both are measured, engagement and enjoyment are usually
   high, but they do not predict objective gains. One controlled study found self-report scores
   uncorrelated with performance (r = .01).

**What to do with this:** treat "g = 0.84" as an upper bound, not a planning number. A realistic
expectation for a well-controlled test of an AI-literacy tool with an independent measure is probably
small to moderate (roughly 0.2-0.4, the size seen in the controlled studies below). That is a hypothesis,
and MV2's pre-registered re-analysis (PLAN-1.md) is set up to test it.

## Tool-by-tool evidence

Design key: **RCT** = randomised; **QE** = controlled, but whole classes assigned (quasi-experiment);
**PP** = one group tested before and after; **SR** = self-report survey only; **Desc** = descriptive or
qualitative.

| tool / programme | audience, reach | best outcome evidence found | design | engagement evidence |
|---|---|---|---|---|
| Experience AI (Raspberry Pi Foundation + Google DeepMind) | ages 11-14; ~2 million learners (Google, arXiv 2604.07601) | 89% of students say they understand AI/ML better; 87% say they understand benefits and risks better ([impact report 2026](https://static.raspberrypi.org/files/about/Experience_AI_Impact_report_2026.pdf)); independent evaluation reports teacher confidence and career awareness | SR | teacher surveys: 93% knowledge up, 87% confidence up; UNESCO ICT prize 2025 |
| Day of AI / RAICA (MIT RAISE) | K-12; ~40,000 sign-ups from 186 countries | descriptive survey of 433 educators and 10 interviews ([CEUR-WS 4349 poster 5](https://ceur-ws.org/Vol-4349/poster5.pdf)); 7-teacher interview study (arXiv 2312.04839); exit-ticket assessments being developed (AAAI 2025) | Desc | teachers report that it met expectations; ask for flexible timing |
| DAILy (MIT RAISE) | middle school, 30 hours | gains in technical understanding, ethics and career awareness, n = 31 [verify numbers] | PP | n/a |
| Code.org / CodeAI AI units (How AI Works, AI for Oceans, AI Foundations, Exploring Generative AI) | K-12, very large | no published student-outcome evaluation found; CodeAI says it gives districts pre/post designs but publishes no results ([codeai page](https://code.org/en-US/codeai)) | none found | teacher quotes only |
| AI4GA "Living and Working with AI" | Georgia middle schools; 1,551 students over 3 years | AI Concept Inventory gains reported (Gelder et al., IJAIED 2025, doi:10.1007/s40593-024-00449-3) [verify numbers and design]; attitude survey, n of about 198: interest in learning AI **fell** from 3.67 to 3.37 (p = .002), comfort from 3.83 to 3.59 (p = .02) (Touretzky et al., AI Magazine 2025, doi:10.1002/aaai.70013) | PP + SR | the virtual run had low engagement; slide-heavy lessons bored students (teacher interviews) |
| Elements of AI (MOOC) | adults; Swedish version n = 33,184 | completion 19.4% (Swedish), 11.9% (global), against a 3.1% average for edX MOOCs ([EduLearn 2021](https://www.ida.liu.se/divisions/aiics/publications/EduLearn-2021-Elements-AI-Teaching.pdf)); course rating 4.65/5 | Desc | completion is the engagement measure |
| Transformer Explainer (Georgia Tech) | non-experts; over 490,000 users | 90-participant between-subjects study against a blog post and a video: significantly higher understanding scores ([CHI 2026, arXiv 2408.04619](https://arxiv.org/abs/2408.04619)); per-condition means not extracted here | between-subjects (random assignment not confirmed in the text read) | 145-person usability phase: 74% preferred the tool; higher enjoyment |
| LearningML (+ Scratch) | Spanish secondary, n = 119 | experimental classes understood AI concepts "more precisely"; digital competence rose more than in the textbook-taught control classes ([Contextos Educativos 36, 2025](https://publicaciones.unirioja.es/ojs/index.php/contextos/article/download/6302/4722/23726)) | QE, mixed methods | qualitative |
| Teachable Machine | vocational high school | experimental group vs traditional instruction on classification concepts; authors call it "highly effective" ([INTEC 3(1), 2024](https://journal.unm.ac.id/index.php/INTEC/article/download/11561/7045)) | QE (assignment not stated) | engagement and motivation hypothesised higher |
| LEGO-based AI-literacy unit (primary STEM) | grade 3, n = 93, 4 intact classes | AI literacy F(1, 90) = 152.51, partial eta^2 = 0.629 after controlling for pretest ([PMC13706255](https://pmc.ncbi.nlm.nih.gov/articles/PMC13706255)); converted that is d of about 2.6 (computed here); a size that large usually points to a researcher-made test aligned with the lesson | QE | n/a |
| Two-hour GenAI-literacy workshop (Clerc et al.) | French middle school, n = 116 (76 workshop, 40 control) | final task score 11.38 (SD 3.87) vs 10.29 (SD 3.04), p = .040; **g of about 0.30 (computed here)**; trained students asked follow-up questions after vague prompts more often (59.2% vs 27.9%, d = 0.80) ([arXiv 2604.01955](https://arxiv.org/html/2604.01955)) | QE (classes by timetable) | self-reported GenAI literacy did not predict scores (r = .01) |
| Brief AI-literacy intervention against over-reliance | high school, n = 36 | no significant drop in over-reliance; self-reported knowledge up on 2 of 3 aspects ([arXiv 2503.10556](https://arxiv.org/pdf/2503.10556)) | RCT (small) | n/a |

## Why the big numbers are fragile

- **Design.** Single-group pre-post designs credit the tool with everything students learn between the two
  tests. In a second-order meta-analysis of AI in education, effects were largest in unclear designs, then
  quasi-experiments, and smallest in true experiments (ResearchGate 406451941) [verify]. Two GenAI
  meta-analyses that did test design found no significant difference (Frontiers in Education 2026,
  doi:10.3389/feduc.2026.1971476, p = .932; Korean ChatGPT-in-English meta-analysis, Educ. Sci. 16(3) 481:
  pre-experimental g = 0.56, k = 22, against quasi-experimental 0.50, k = 4). So the design effect is an
  open question, not a settled one.
- **Publication bias.** An umbrella review of 53 GenAI-and-learning meta-analyses (Cetin 2026, Research
  Square rs-11962728) rates 47 of them "critically low" on AMSTAR 2 and reports one case in which bias
  correction moved g from 0.84 to 0.08 [verify; from a newsletter summary]. A 57-study GenAI meta-analysis
  in higher education fell from 0.804 to 0.354 for achievement after trim-and-fill.
- **Measures.** Self-reports and researcher-made tests aligned with the lesson give larger effects than
  independent tests, and Liu et al. found knowledge outcomes (g = 0.965) larger than skills (0.672).
  Validated instruments now exist: GLAT (20 items, 2PL IRT, alpha = 0.76), a middle-school AI-knowledge
  instrument validated on 2,390 students, and an AI4GA concept inventory. Most tool studies do not use them.
- **Size of comparable effects.** Across 750 education RCTs with standardised outcomes, Kraft (2020,
  Educational Researcher) put the median effect near 0.10 SD. A recent 19-university RCT of an
  instructor-designed AI tutor found +0.26 SD at class level (arXiv 2611.19099), with no effect on
  engagement or satisfaction.

## Engagement against learning outcomes

- Engagement is the most often reported "outcome" and the least diagnostic: Experience AI, Day of AI,
  Elements of AI and Transformer Explainer all report high enjoyment or preference.
- Where both were measured, engagement and learning do not move together. In Clerc et al., self-reports were
  unrelated to performance. In AI4GA, interest in learning AI fell over a 9-week elective even as concept
  scores were reported to rise. In the 19-university AI-tutor RCT, learning rose without any engagement gain.
- Hands-on, build-a-model tools (Teachable Machine, LearningML, Transformer Explainer's live GPT-2) are
  the common thread in the studies with controls. Slide- and video-heavy lessons drew the engagement
  complaints (AI4GA teacher interviews).

## What a buyer or a school should ask a vendor

1. Was there a comparison group taught the same topic another way (not just "no lesson")?
2. Was the knowledge test independent of the lesson materials (e.g., GLAT or a published inventory)?
3. Is the effect measured weeks later, not just at the end of the session?
4. Are engagement numbers reported next to, not instead of, learning numbers?

None of the four large programmes above currently publishes a result that passes questions 1 and 2.

## What is new here and what is not

The two meta-analyses, the umbrella review and every study above are other people's work, and this
document only assesses them. What has not been done, as far as our 2026-12-29 searches found, is a
design-stratified and bias-corrected estimate for interventions that **teach about AI** (the umbrella
review covers GenAI used as a learning aid, not AI literacy). MV2's PLAN-1.md pre-registers that test.

## Sources (all accessed 2026-12-29)
Liu et al. 2026 summary: https://edtechdev.github.io/aied/articles/liu-ai-literacy-interventions-meta-analysis-2026/ ;
https://www.sciencedirect.com/science/article/pii/S1747938X26000527 ; Yu et al. 2026:
https://onlinelibrary.wiley.com/doi/10.1002/jcal.70308 ; Cetin 2026: https://www.researchsquare.com/article/rs-11962728/v1 ;
Clerc et al.: https://arxiv.org/html/2604.01955 ; Transformer Explainer: https://arxiv.org/abs/2408.04619 ;
AI4GA: https://ai4ga.org/wp-content/uploads/2025/07/AI-Magazine-2025-Touretzky-Artificial-intelligence-education-in-Georgia-middle-schools.pdf ;
Experience AI: https://static.raspberrypi.org/files/about/Experience_AI_Impact_report_2026.pdf ; Day of AI:
https://ceur-ws.org/Vol-4349/poster5.pdf ; Elements of AI: https://www.ida.liu.se/divisions/aiics/publications/EduLearn-2021-Elements-AI-Teaching.pdf ;
LEGO unit: https://pmc.ncbi.nlm.nih.gov/articles/PMC13706255 ; LearningML: https://publicaciones.unirioja.es/ojs/index.php/contextos/article/download/6302/4722/23726 ;
brief RCT: https://arxiv.org/pdf/2503.10556 ; 19-university RCT: https://arxiv.org/pdf/2611.19099v1 ;
Frontiers GenAI meta-analysis: https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1971476/full ;
Korean meta-analysis: https://doi.org/10.3390/educsci16030481 .
Kraft 2020 (Educational Researcher 49(4)) is cited from memory of the published paper [verify page numbers].
