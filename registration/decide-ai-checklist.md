# DECIDE-AI checklist — DUET mapping (DRAFT)

Prepared 1 December 2026 against PROTOCOL.md v0.2.

DECIDE-AI is the reporting guideline for early-stage, live clinical evaluation of
AI decision-support systems, with its weight on human factors: how real users
actually work with the system. It is written for reporting a completed evaluation,
so this mapping splits into (a) what the pilot's design already satisfies and
(b) design decisions that must be taken NOW so the eventual pilot report can
satisfy the item at all. Item descriptions are paraphrases by topic; verify
wording against the published DECIDE-AI checklist (equator-network.org) before
submission anywhere. Status key: **Met** / **Partial** / **Decide now**.

| # | DECIDE-AI asks for | Where DUET stands | Status |
|---|---|---|---|
| 1 | Title/abstract identify an early-stage evaluation of an AI decision-support system and its stage | DUET is framed as a pilot/feasibility-stage instrument test throughout | Met |
| 2 | Rationale: the clinical problem, the AI's intended role, and the evidence gap at this stage | Protocol §1; the gap claim is now evidence-checked (prior one-off studies, no shared instrument) | Met |
| 3 | Intended use and users specified | Users specified (§4.4); intended use implied | Partial — same setting sentence as SPIRIT-AI action #3 |
| 4 | Study design and setting described, including how the evaluation setting differs from real use | Facilitated sessions, synthetic cases; §9 already states synthetic cases are cleaner than wards and detection here is an upper bound | Met |
| 5 | Participants: characteristics that matter for human factors (role, experience, prior exposure to the system/AI) | Cadre recorded; prior AI use recorded as a covariate (§4.4). Years of experience / seniority not yet a recorded field | Partial — add years-in-practice (or year of study) to the participant record; it is one field in the runner |
| 6 | The AI system: name, version, developer, and how it was produced | Simulated assistant in the pilot — see SPIRIT-AI action #1 | Decide now — same protocol paragraph covers both checklists |
| 7 | Inputs and outputs: what goes in, what comes out, in what form | Cases in; a single written assistant answer out, presented after the participant's own decision is locked | Met |
| 8 | Integration and workflow: where the system sits in the user's workflow, and what happens around it | The two-step session flow is the workflow (§4.2); facilitation is by the session script | Met for a simulated evaluation |
| 9 | Human factors / usability evaluated, not assumed | **Not yet instrumented.** Feasibility criteria mention session length and case ambiguity, but there is no structured capture of usability, workload or trust from participants | **Decide now — add a short post-session questionnaire (clarity, realism, workload, trust in the assistant, willingness to use) plus a facilitator log; without data collected at the session, this item can never be reported** |
| 10 | Outcomes: system performance AND user behaviour AND safety, defined in advance | §3 endpoints cover behaviour and error outcomes in depth; "safety" is expressed as harm grades of planted errors | Met |
| 11 | Errors and failures: how errors in the AI's output were classified and counted | The 7-type, harm-graded taxonomy exists precisely for this; catch criteria per case | Met — strongest DECIDE-AI area |
| 12 | Analysis methods match the early-stage purpose (estimation over significance) | §6: CIs, descriptive splits, no significance claims on pilot numbers | Met |
| 13 | Learning / familiarisation: whether users were trained or practised before measurement, and whether performance changed with exposure | Participants get instructions and a script (§4.2, pilot materials) but there is no practice case and no within-session learning analysis | Partial — add one unscored practice case at session start, and pre-state a first-half vs second-half detection comparison as exploratory |
| 14 | Ethics: consent, and the handling of the study's effect on participants | Consent + incomplete disclosure + full debrief including every missed error (§8) | Met — ethics-review position still open (SPIRIT-AI #17) |
| 15 | Limitations and generalisability stated | §9 states four limitations in advance, including planted-vs-real error distribution and raised vigilance under consent | Met |
| 16 | Funding, conflicts, and availability of the system and data | No funding/conflicts (to confirm at filing); protocol, materials and (later) anonymised data public in the repository | Met |

## Actions this checklist generates

1. Add a brief post-session questionnaire + facilitator log to the pilot materials
   (covers #9 — the only DECIDE-AI item that is impossible to retrofit).
2. Add years-in-practice / year-of-study to the participant record (#5).
3. Add one unscored practice case to the session flow and pre-state the
   first-half vs second-half exploratory comparison (#13).
4. The shared actions from the SPIRIT-AI sheet: AI-system paragraph, structured
   abstract, intended-use setting sentence, ethics-review position.
