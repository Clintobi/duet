# OSF Pre-registration — DUET (DRAFT, not filed)

Prepared 1 December 2026 from PROTOCOL.md v0.2. This document mirrors the OSF
Preregistration template so filing is a copy across. Items marked **[BUCHI]** need
his input or decision. Nothing here has been submitted anywhere.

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
- **[BUCHI]** Case validators and any co-investigators to be named before filing.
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
discipline. **[BUCHI]** Confirm whether institutional ethics review (e.g. EKSUTH)
is required or being sought before the pilot; the registration should state the
position before filing.

**Data and materials availability**
Protocol, case bank (validated versions), taxonomy, rubric, session runner and
analysis notebook: public at https://github.com/Clintobi/duet. Anonymised pilot
data to be added to the repository's data folder after collection and scoring.

**Funding and conflicts**
No funding. No conflicts of interest to declare. **[BUCHI]** Confirm wording.

**Registration timing**
To be filed on OSF before the first pilot session. The GitHub repository's
commit history and this protocol's changelog (v0.1, v0.2, both 1 Dec 2026,
pre-data) are the interim dated record until filing.
