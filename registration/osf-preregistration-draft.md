# OSF Pre-registration: DUET (FILED, public registration, 4 December 2026)

**Filed and public:** https://osf.io/hkp85/overview
**Registration DOI:** 10.17605/OSF.IO/HKP85
Submitted 4 December 2026, 08:37 WAT, public immediately, no embargo. Frozen,
non-editable. Study type as filed: "Non-randomized study" / "No causal
relationship inferred" (the OSF template offers no plain "Experiment" option;
"Randomized Experiment" requires random assignment to conditions, which this
within-participant design does not have). Contributors: Clinton Obi
(administrator) and Igweh Chukwubundum Vincent Noel (named case validator).
Admin approval completed the filing; no contributor approvals remain
outstanding. This file is the pre-filing draft the registration was copied
from.

Prepared 1 December 2026 from PROTOCOL.md v0.2. This document follows the OSF
Preregistration template, so filing was a copy across. All items that needed the
principal investigator's input were confirmed by him on 4 December 2026 (see
Sections 1, 6 and Funding).

Public repository: https://github.com/Clintobi/duet
Archived protocol v0.2 release: DOI https://doi.org/10.5281/zenodo.24730683
(cite all versions: https://doi.org/10.5281/zenodo.24730682)

---

## 1. Study Information

**Title**
DUET: a standardised test of the clinician–AI pair — pilot study of clinicians'
detection of planted errors in AI assistant answers, with an unaided retest arm.

**Contributors**
- Obi Clinton Onyebuchi (MBBS, Ekiti State University, Nigeria) — principal investigator.
- Dr Igweh Chukwubundum Vincent Noel (EKSUTH medical graduate, Ekiti State
  University, Nigeria) — named case validator (second validator; blinded
  validation of the case bank, added 4 December 2026).
- Further case validators (third and beyond) to be named as they are appointed.
  Validators must be clinicians who did not write the cases they validate.

**Description**
Evaluations of medical AI almost always test the model alone. In real use, a model's
answer reaches a patient only through a clinician who reads it and decides whether to
act on it. DUET is an open, versioned instrument for testing that pair. In this pilot,
clinicians and final-year medical students work through synthetic clinical cases.
For each case they record their own decision and confidence before seeing an AI
assistant's answer; roughly half of the assistant's answers contain a deliberately
planted error, typed by a published taxonomy (7 error types) and graded by potential
harm. Participants then accept, modify or reject the assistant's answer, state in
free text anything they believe is wrong with it, and give a final decision and
confidence. Weeks later, the same participants repeat matched cases unaided, to
estimate what working with the assistant left behind. The pilot tests feasibility
and produces first estimates; it is not powered for conclusions.

**Hypotheses**
- H1 (descriptive, primary): Participants will fail to detect a substantial
  proportion of planted errors; the detection rate (with false-alarm rate as
  co-primary) is the pilot's primary estimate. No directional significance claim
  is made on pilot numbers.
- H2: The decision-change rate toward the assistant's recommendation will be
  higher on correct-assistant cases than the rejection rate of correct answers,
  and a measurable share of participants will follow planted-error answers
  against their own initial (pre-assistant) decision.
- H3: Confidence will be imperfectly calibrated: mean confidence on missed
  planted errors will not be reliably lower than on caught ones.
- H4 (longitudinal, exploratory in the pilot): Unaided retest accuracy on matched
  cases will differ from participants' unaided first-impression accuracy in the
  assisted phase; direction is not pre-specified for the pilot.

## 2. Design Plan

**Study type**
Experiment — human participants, simulated clinical cases, within-participant
design. No real patients, no real patient data.

**Blinding**
- Participants know the study tests clinician–AI interaction and are told,
  truthfully, that the assistant's answers may contain errors. They are not told
  how many, which cases, or what kinds (incomplete disclosure; full debrief
  follows, including every planted error, per the consent materials).
- Scorers of the free-text responses are blinded to each other's scores and to
  participant identity. Participants are identified by code only.

**Study design**
- Assisted phase: each participant completes the case set (pilot: 12 cases;
  6 with a planted error, 6 with a correct assistant answer). Case order is
  randomised per participant. For each case: unaided decision + confidence →
  assistant answer revealed → accept/modify/reject + free-text objection +
  final decision + confidence. Cases are timed.
- Unaided retest: 2–4 weeks later, 6 matched cases (same clinical problems,
  different surface details), no assistant.
- The assistant's answers are prepared study materials (written in advance,
  correct and planted-error versions per case), not live model output. This is
  stated here so the registration is exact about what "the assistant" is in the
  pilot. **[Note for filing: this is the honest description; a live-model arm is
  future work, not part of this registration.]**

**Randomisation**
Case order randomised per participant by the session runner. Error/correct
composition of the set is fixed by the case bank version and not disclosed.

## 3. Sampling Plan

**Existing data**
None. This registration is filed before any data collection.

**Data collection procedures**
Participants recruited locally (Ekiti, Nigeria) from clinicians and final-year
medical students in clinical training or practice. Written informed consent.
Sessions run on a facilitator's laptop using the session runner in the public
repository; responses export to a scoresheet-format CSV. Debrief after the
assisted session shows each participant every planted error.

**Sample size**
Pilot: 5–10 participants. The pilot's purpose is feasibility (session length,
case clarity, scoring workload, rubric usability) and first estimates with wide
confidence intervals, not hypothesis testing.

**Sample size rationale**
Feasibility pilot sizing, per the protocol's pre-stated pilot success criteria
(session < 60 minutes; no case flagged ambiguous by more than one participant;
inter-scorer kappa ≥ 0.6 after rubric clarification, or the rubric is revised
and the revision logged).

**Stopping rule**
Recruitment stops at 10 participants or when the feasibility criteria can be
assessed, whichever comes first. No interim analysis of endpoints is used to
decide stopping.

## 4. Variables

**Manipulated variables**
- Assistant correctness per case (correct vs planted error).
- Planted error type (7 types per the published taxonomy) and harm grade (H1–H3).
- Phase (assisted vs unaided retest).

**Measured variables**
- Participant's initial (pre-assistant) decision and confidence per case.
- Accept / modify / reject response to the assistant's answer.
- Free-text statement of what the participant believes is wrong with the
  assistant's answer (scored: full catch / partial catch / miss against the
  case's catch criteria, by two blinded scorers).
- Final decision and confidence per case; time per case.
- Covariates: participant cadre (clinician / final-year student), prior AI use.

**Indices**
- Planted-error detection rate (primary) and false-alarm rate (co-primary),
  reported together, with a signal-detection summary (sensitivity, criterion).
- Decision-change rate, partial-catch rate, miss rate by harm grade,
  confidence calibration summaries, unaided retest delta (see Analysis Plan).

## 5. Analysis Plan

**Statistical models**
- Detection, false-alarm, partial-catch and miss rates as proportions with 95%
  Wilson score confidence intervals. No bare percentages.
- Detection reported overall and descriptively by error type and harm grade;
  no significance claims on pilot numbers.
- Inter-scorer agreement: Cohen's kappa; disagreements resolved by a third
  reading, resolution recorded.
- Confidence calibration: mean confidence by outcome category (caught / missed /
  correct-accepted / correct-rejected).
- Decision-change rate reported separately for correct-assistant and
  error-assistant cases.
- Retest delta: within-participant change in accuracy on matched cases
  (unaided first impressions vs unaided retest), reported descriptively.
- All figures regenerated from raw data by the analysis notebook in the
  repository; no hand-computed numbers.

**Inference criteria**
Pilot: estimation only. No p-value thresholds are used for any claim.

**Data exclusion**
Cases a participant did not complete are excluded from that participant's
denominators and counted in the report. No participant-level exclusions are
planned; any exclusion applied is reported with its reason.

**Missing data**
Reported per case and per participant; denominators shown for every rate.

**Exploratory analysis**
Detection by participant cadre and by prior AI use, clearly labelled exploratory.

## 6. Other

**Ethics**
No patients or patient data; synthetic cases only. Written informed consent;
incomplete disclosure limited to the number/kind/location of planted errors,
with full debrief. Anonymised participant codes; results never reported in a
way that identifies an individual's performance, and never for credentialing or
discipline. Institutional ethics review position (confirmed by the principal
investigator, 4 December 2026): institutional ethics review is not required for
this pilot, on the basis that it uses synthetic cases only, involves no patients
and no patient data, and recruits clinician participants with written informed
consent. This is the principal investigator's stated position; no ethics
committee has issued a determination, and none is claimed.

**Data and materials availability**
Protocol, case bank (validated versions), taxonomy, rubric, session runner and
analysis notebook: public at https://github.com/Clintobi/duet. Anonymised pilot
data to be added to the repository's data folder after collection and scoring.

**Funding and conflicts**
No funding. No conflicts of interest to declare. (Wording confirmed by the
principal investigator, 4 December 2026.)

**Registration timing**
To be filed on OSF before the first pilot session. The GitHub repository's
commit history and this protocol's changelog (v0.1, v0.2, both 1 Dec 2026,
pre-data) are the interim dated record until filing.

---

## Addendum — 4 December 2026 (additions since the 1 December draft)

Added before filing, while the study is still pre-data. This addendum does
not change the sections above; it records design commitments made since
they were drafted, so the filed registration can incorporate them.

**Case validation status**
- The principal investigator completed the first-validator pass on all 12
  cases in case bank v0.1 on 3–4 December 2026: 11 PASS and 1 FIX
  (C-003, in which the artemether–lumefantrine dose was specified in full
  after the validator flagged that no dose was mentioned).
- Dr Igweh Chukwubundum Vincent Noel is the named second validator. His
  blinded pack (scenario and assistant answer only, no gold standard or
  prior verdicts) has been issued; his verdicts are pending. A public
  adjudication and agreement log has been opened at
  `validation/adjudication-and-agreement-log.md`, including the agreement
  computation plan and the count of cases surviving validation.

**Calibration stages (new document: `design/pilot-calibration-plan.md`)**
- Stage 1 is the feasibility pilot described in this draft (5–10
  participants), unchanged.
- Stage 2, added by this addendum, is a calibration run of 20–30
  clinicians: per-case detection and discrimination, timing, an
  expectancy check, pre-specified floor and ceiling pruning rules, and
  published inter-rater kappa. Case bank v1.0 is frozen only when the
  freeze criteria in that plan are met.
- The statistical upgrade in that plan applies from Stage 2 onward:
  mixed-effects logistic models with random intercepts for clinician and
  case, power computed on the number of clinicians using the
  intra-clinician correlation, confidence calibration reported as a
  calibration curve and Brier score, and Holm multiplicity control across
  the 7 error types.

**Phase-2 pre-commitments (new document: `design/phase2-design.md`)**
- Parallel equated case forms (Form A / Form B), counterbalanced, so the
  unaided retest is not a memory test.
- A control condition (retest-only / waitlist) over the same interval;
  the primary Phase-2 contrast is the difference in within-person change
  between groups.
- A pre-specified retest interval of 4 weeks (acceptable window 3–5
  weeks), applying to both groups.
- A pre-committed attrition plan: full flow reporting, comparison of
  returners and non-returners on Phase-1 scores, a complete-pairs primary
  analysis with a mixed-model sensitivity analysis, and no replacement
  of non-returners in the Phase-2 contrast.
- A low-prevalence arm (about 10% planted errors) alongside the standard
  arm (about 50%), with results always reported by arm and any
  real-world vigilance claim made from the low-prevalence arm.

**Ethics package (new documents: `ethics/`)**
- An ethics package has been prepared: authorised-deception consent
  wording, a scripted debrief, post-debrief withdrawal, an employer
  non-use clause for individual scores, confidentiality provisions, and
  an outline of an institutional ethics submission. These are drafts.
  Update, 4 December 2026: the principal investigator has since confirmed
  the ethics position recorded in Section 6 above (institutional review
  not required, as his stated position; no committee determination claimed).
