# Which educational technologies improve learning, and what to build next (January 2027)

MV2 of Munim, Inc. Made with AI agents working in his name; no human expert has checked it yet. Text CC BY 4.0.
Searches and reading done 2027-01-01. Every number is quoted from the linked source. Items marked [verify]
came from a secondary summary or search snippet and should be checked against the paper before reuse.
This document evaluates other people's studies; the only new data in this repository is `studies.csv`
(PLAN-1 coding, see CODING-LOG.md).

## The short answer

1. **The rule that matters most is to judge a tool by a test students take without it.** When the test
   allows the tool, many technologies look strong. On tests taken without it, the best large trials range
   from clear harm to moderate gains.
2. **Generic chatbot access does not improve learning and can harm it.** In the two largest trials of
   general or course-integrated AI tutors, learning fell (high-school maths: grades down 17% for
   unguarded GPT-4; a 2,379-student university trial: final grades down 0.37 SD within the same course).
3. **Designed, supervised use does better.** A teacher-supervised after-school GPT-4 programme (+0.31 SD),
   instructor-built AI tools across 19 universities (positive on proctored exams) and AI used as a tutor
   rather than a ghost-writer (+0.28 SD, +0.21 SD a week later) are the positive results. These are only a
   handful of trials, so this is a pattern, not a law.
4. **Engagement is a poor proxy for learning.** Students felt they learned more with a guardrailed tutor
   while exam scores did not move. One AI tutor cut participation in other course activities by 0.90 SD.
   Instructor-built tools raised exam scores with no change in engagement.
5. **For perspective:** the median effect across 747 education RCTs with standardised tests is about
   0.10 SD (Kraft 2020, as cited in arXiv 2607.08849). A tool showing g = 0.8 or more on its own
   researcher-made test should be treated as unverified until a controlled test with an independent
   measure confirms it.

## The strongest controlled evidence (2024-2026)

| technology | trial | learning on a test taken without the tool | engagement / other | source |
|---|---|---|---|---|
| Unguarded GPT-4 chat ("GPT Base") | field experiment, ~1,000 Turkish high-school maths students | practice +48% while available; **exam grades -17%** after access removed | students did not perceive they learned less | Bastani et al., PNAS 122(26) e2422633122 (2025) |
| Guardrailed GPT-4 tutor with teacher-written hints ("GPT Tutor") | same trial | practice +127%; **exam effect about zero** (harm removed, no gain) | students *perceived* better performance; more time on the tool | same |
| Course-integrated GenAI tutor, US public university | RCT, 2,379 undergraduates, 30 instructors | **final grades -0.37 SD** (same-course comparison; -0.27 to -0.37 across specifications) | LMS participation -0.90 SD; larger losses for first-generation students | Liu, Sweet et al., EdWorkingPaper 26-1598 (Oct 2026), doi:10.26300/y3f8-vh05 |
| Instructor-designed AI tools | pre-registered RCT, 7,200 students, 19 universities, 3 semesters | **positive** on proctored in-person exams (about +0.26 SD at class level per our 2026-12-29 reading [verify]) | no change in engagement or course evaluations | Li, Bray, Martin et al., arXiv 2611.19099 |
| Teacher-supervised GPT-4 (Copilot) after-school English, in pairs | RCT, 9 schools, Edo State, Nigeria, 6 weeks | **+0.31 SD** programme test; +0.21 SD on the regular term exam | about $48 per pupil; endline missing for about a third of students | De Simone et al., World Bank PRWP 11125 (2025) |
| Off-the-shelf AI during a study-and-write task | supervised RCT, undergraduates | **+0.28 SD** immediately, **+0.21 SD** a week later [verify v2 numbers]; gain only for students who used AI as a tutor, not as a writer | students reported enjoying learning more | Contractor & Reyes, arXiv 2607.08849 |
| AI tutor supervised by human tutors (UK maths) | Google/Eedi study | +5.5 percentage points on novel questions vs expert human tutoring alone [verify]; company-authored | a larger UK trial (about 1,200 students, Mar-Aug 2026) is registered, results not found | LearnLM Team 2026; AEA registry 18079 |
| Tools that teach *about* AI | mostly quasi-experiments and pre-post studies | coded effects so far range from g = 0.00 to g = 3.24, all on researcher-made tests (studies.csv) | high enjoyment reported almost everywhere | ASSESSMENT.md, CODING-LOG.md |

## Three patterns, and whose work found them

**Tool-assisted performance is not learning.** This is now well documented by others. An umbrella review
of 53 GenAI meta-analyses (Cetin 2026, Research Square rs-11962728) recommends coding "assisted vs
unassisted" outcomes as a standard moderator. A pre-registered meta-analysis of GenAI in programming
(arXiv 2605.04779) found exam environment was the strongest moderator (45.49% of heterogeneity): large
effects when AI was allowed during assessment, no reliable effect when it was not. arXiv 2612.45142
reports about +0.8 SD with the tool and about +0.1 SD without it in nine studies that measured both
[verify]. The most-cited ChatGPT meta-analysis (Wang & Fan 2025, g = 0.867) has been reported as retracted
[verify against the journal notice]. We add nothing new here. We only apply the rule.

**Engagement can move in the wrong direction.** Three large trials separate engagement from learning:
perceived learning rose without exam gains (Bastani), participation in other course activities fell
sharply (Liu, Sweet et al.), and exam scores rose while engagement stayed flat (Li et al.). Engagement
metrics such as time-on-tool, completion and satisfaction should be reported next to learning results,
never instead of them.

**Who shapes the tool matters.** The positive trials put a teacher or instructor between the model and the
student: instructor-built tools, teacher-written hints, supervised lab sessions, prompts that push
reasoning. The negative ones gave students a general tool. This rests on about six trials with
different populations, so it is a working hypothesis.

## Proposed tools and methods

Each proposal states how new it is and what would show it works. None has been built or tested yet.

**P1. An "independence gap" meter inside AI tutors.** The tutor regularly mixes in short AI-off retrieval
items on the skills just practised. It tracks, per student and skill, the gap between accuracy with help
and accuracy without it, and when the gap widens it automatically cuts back help (hints before answers,
then hints only). *Evidence behind it:* Bastani's +127% practice vs 0 exam gap is exactly this gap, made
visible too late. *How new:* mastery-without-hints rules exist in classic intelligent tutors ("assistance
dilemma", Koedinger & Aleven 2007). Measuring the gap live and using it to control help in an LLM tutor is,
as far as our searches went, not published as a tested design. *Test:* a classroom A/B test against the
same tutor without the meter, with a delayed AI-off exam as the primary outcome.

**P2. Displacement-aware evaluation.** Every edtech trial also reports what the tool displaced: minutes of
practice, forum posts, office hours and LMS activity, measured in both arms. *Why:* the university trial's
-0.90 SD participation drop is a likely route to its grade loss. Most trials never measure it. *How new:*
a reporting standard rather than a discovery, so it is modest, but it is cheap and checkable.

**P3. Instructor-authored guardrail kits.** Templates that let a teacher set, in minutes, what the AI may
and may not do for one assignment (hint ladder, no final answers, required student attempt first). This
follows the two positive designs (instructor-built tools; teacher-written hints). *How new:* low. Products
like this exist. The value is in testing them under P1 and P2 rules.

**P4. For tools that teach about AI: hands-on model building, measured independently.** The controlled
studies with the clearest gains use build-a-model tools (Teachable Machine, LearningML, LEGO units). Every
coded study so far uses a researcher-made test, often aligned with the lesson. Pair these tools with an
independent, validated test (for example GLAT) and an active control. Whether the field's headline
g = 0.84 holds under those conditions is what MV2's pre-registered PLAN-1 tests (see below).

## Where PLAN-1 stands

Seven effect rows from six studies are coded in `studies.csv` (five rows controlled, two single-group
pre-post). Each g and v is recomputed from the source's own numbers by `test_studies.py`. PLAN-1 needs at
least ten studies in each design group before any hypothesis is tested, so **there is no result yet**. The
effects coded so far range from 0.00 to 3.24 and all come from researcher-made instruments. The test
checks that no verdict has been claimed.

## Sources (accessed 2027-01-01 unless noted)
Bastani et al. 2025: https://www.pnas.org/doi/10.1073/pnas.2422633122 ;
Liu, Sweet et al. 2026: https://edworkingpapers.com/ai26-1598 ;
Li et al. 2026: https://arxiv.org/abs/2611.19099 ;
De Simone et al. 2025: https://voxdev.org/topic/education/how-ai-tutors-improved-learning-nigeria ;
Contractor & Reyes 2026: https://arxiv.org/abs/2607.08849 ;
LearnLM/Eedi follow-up registration: https://www.socialscienceregistry.org/trials/18079 ;
Cetin 2026: https://www.researchsquare.com/article/rs-11962728/v1 ;
GenAI in programming meta-analysis: https://arxiv.org/abs/2605.04779 ;
"Is AI the new calculator?": https://arxiv.org/abs/2612.45142 ;
Weidlich et al. 2025 (critique of ChatGPT effect sizes): https://onlinelibrary.wiley.com/doi/10.1111/jcal.70105 .
