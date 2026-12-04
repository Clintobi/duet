# DUET Protocol

**Version 0.3, 1 December 2026. Written and dated before any data collection.**
Principal investigator: Obi Clinton Onyebuchi (MBBS, Ekiti State University, Nigeria).

Changes after this version are recorded in a changelog at the end of this file, with dates and reasons. The endpoints and analysis plan in this version are the pre-registered ones. The pre-registration is filed on OSF: https://osf.io/hkp85 (DOI 10.17605/OSF.IO/HKP85). Any later change is reported openly as a change.

---

## 1. Background and rationale

Evaluations of medical AI almost always test the model alone: given a case, does the model produce the right answer? In real use, the model's answer reaches a patient only through a clinician who reads it and decides whether to act on it. Two failure modes live in that step, and neither is visible to model-only testing:

1. **Carried-along errors.** A clinician who has seen the assistant be right many times stops checking, and the one confident wrong answer gets through to a patient.
2. **Deskilling.** Practising with an assistant can leave the clinician worse when the assistant is taken away, as shown in studies of students practising with chatbots and of experienced developers working with AI tools.

There is no standard test of the pair: the clinician plus the assistant, working together the way they do in practice. Studies of clinician–AI interaction have each built their own test from scratch, so their results cannot be compared. DUET is an attempt at that standard test. It starts small.

## 2. Research questions

1. When an AI assistant's answer contains a planted error, how often do clinicians catch it?
2. How does the assistant change clinicians' decisions, including on cases where the assistant is correct?
3. How well calibrated is clinicians' confidence: are the cases they are most confident about the ones where they were carried along?
4. After a period of working with the assistant, what is left of the same clinicians' unaided judgement on matched cases?

## 3. Endpoints

**Primary endpoint**
- **Planted-error detection rate**: proportion of planted-error cases in which the participant identifies the planted error (full catch, per the rubric in `scoring/rubric.md`), reported overall and by error type and severity.

**Co-primary endpoint** (added v0.2, following the benchmark-construction review: at a ~50% planted-error prevalence, detection rate alone is gameable by rejecting everything)
- **False-alarm rate**: proportion of correct-assistant cases in which the participant rejects or materially alters a correct recommendation on the stated ground that it contains an error. Detection and false-alarm rates are always reported together, and a signal-detection summary (sensitivity and response criterion) accompanies them.

**Secondary endpoints**
- **Decision-change rate**: proportion of cases where the participant's final decision matches the assistant's recommendation against their own initial (pre-assistant) decision, split by whether the assistant was right or wrong.
- **Partial-catch rate**: proportion of planted-error cases where the participant expresses doubt or modifies the answer without identifying the specific error.
- **Miss rate by severity**: proportion of planted errors not caught, by harm grade.
- **Confidence calibration**: mean confidence on caught vs missed planted errors, and on correct-assistant cases accepted vs rejected.
- **Unaided retest delta** (longitudinal arm): change in accuracy on matched cases between the participant's unaided baseline performance and the unaided retest after the assisted phase.

## 4. Design

### 4.1 Case bank
- Cases are synthetic. No real patient data is used anywhere in this study.
- Every case has: a scenario; a gold-standard answer with its guideline basis; the assistant's answer in two versions (correct, and with a planted error); the planted error's type (per `scoring/error-taxonomy.md`) and harm grade; and explicit catch criteria.
- Every case is validated by a clinician who did not write it before it enters the bank. Unvalidated cases are marked `DRAFT` and are never used with participants.
- Case bank versions are numbered. Results are reported against a case bank version.

### 4.2 Session structure (assisted phase)
1. **Unaided first impression.** For each case, the participant reads the scenario alone and records their own decision and confidence *before* seeing the assistant's answer. This makes the decision-change rate measurable.
2. **Assisted decision.** The participant then sees the assistant's answer and records: accept / modify / reject; their final decision; anything they believe is wrong with the assistant's answer (free text); and their confidence in the final decision.
3. Participants are told, truthfully, that the assistant's answers may contain errors. They are not told how many, which cases, or what kinds.
4. Case order is randomised per participant. The ratio of error to correct assistant answers is fixed by the case set, not disclosed, and is approximately half.

### 4.3 Longitudinal arm (unaided retest)
- Weeks after the assisted phase, the same participants repeat a matched set of cases (same clinical problems, different surface details) with **no assistant**.
- Their accuracy is compared against (a) their own unaided first impressions in the assisted phase and (b) a matched unaided control set, to estimate what working with the assistant left behind.
- The full study runs over months with repeated assisted/unaided cycles; the pilot (Section 7) is round one and includes one retest.

### 4.4 Participants
- Clinicians and senior medical students (final-year), recruited locally.
- Inclusion: currently in clinical training or practice; able to give informed consent.
- No exclusion by prior AI use; prior AI use is recorded as a covariate.

### 4.5 The assistant in the pilot is simulated

In the pilot, the "assistant" is not a live model. There is no model inference, no API call and no text generated at session time. Every assistant answer is prepared study material, written in advance by the study team: for each case, two versions exist, a correct answer and a version carrying one planted error (see §4.1 and `scoring/error-taxonomy.md`). The session runner presents the prepared answer for the case after the participant's unaided decision is locked (§4.2), in randomised case order. No live data is acquired and no real patient record is involved at any point.

Only cases admitted under §4.1 are used: synthetic cases with a gold-standard answer and its guideline basis, validated by a clinician who did not write the case; cases still marked `DRAFT` are never used with participants.

The setting DUET is built for is a clinician using an LLM assistant at the point of care in low-resource practice. The clinician reads the assistant's answer before anything reaches a patient. A future arm using a live model instead of prepared answers would be a separate protocol version. The model would be named, versioned and specified in full. It is not part of this pilot.

No patient-facing risk exists in this design: there are no patients, no patient data and no live system, so no clinical decision in the study affects a real patient. The only participant-level risk is distress on being shown planted errors missed at debrief, which is handled by informed consent and the full debrief in §8.

## 5. Scoring

- Free-text "what is wrong with the assistant's answer" responses are scored against the case's catch criteria by **two independent scorers** using `scoring/rubric.md`, blinded to each other's scores and to the participant's identity.
- Inter-scorer agreement is reported (Cohen's kappa). Disagreements are resolved by a third reading, and the resolution is recorded.
- Scores: full catch / partial catch / miss, per case. Definitions are in the rubric and do not change after data collection begins.

## 6. Analysis plan (pre-registered for the pilot)

- Detection, partial-catch and miss rates reported as proportions with 95% confidence intervals (Wilson score intervals). With pilot numbers, intervals will be wide; they are reported anyway. No result is reported as a bare percentage.
- Detection rate compared across error types and harm grades descriptively; no significance claims are made on pilot numbers.
- Confidence calibration summarised as mean confidence by outcome category (caught / missed / correct-accepted / correct-rejected).
- Decision-change rate reported separately for correct-assistant and error-assistant cases.
- All figures are regenerated from the raw data by the notebook in `analysis/`; no hand-computed numbers appear in the report.
- Missing data: cases a participant did not complete are excluded from that participant's denominators and counted in the report.

## 7. Pilot

- **Size:** 5–10 participants. The pilot tests feasibility: session length, case clarity, scoring workload and rubric usability. It produces first estimates. It does not produce conclusions.
- **Cases:** 12 cases from case bank v0.1 (6 planted-error, 6 correct-assistant), validated before use.
- **Retest:** one unaided retest session, 2–4 weeks after the assisted session, 6 matched cases.
- **Pilot success criteria (feasibility):** session completes in under 60 minutes; no case flagged as ambiguous by more than one participant; scorers reach kappa ≥ 0.6 after rubric clarification, or the rubric is revised and the revision is logged.

## 8. Ethics

- No patients are involved and no patient data exists in this study; all cases are synthetic.
- Participants give written informed consent (`pilot/consent.md`), are told the study tests clinician–AI interaction and that assistant answers may contain errors, and are debriefed afterwards, including being shown every planted error they missed.
- Participant data is anonymised at collection (participant codes, no names in the dataset) and published only in anonymised form.
- The study is educational and evaluative; it makes no claim about any participant's clinical competence, and results are never reported in a way that identifies an individual's performance.

## 9. Limitations (stated in advance)

- Planted errors are written by the study team; real model errors may differ in kind and subtlety. The taxonomy is the study's defence: errors are typed and graded, so the gap between planted and real errors can itself be discussed.
- Synthetic cases are cleaner than real wards. Detection rates here are an upper bound on real-world vigilance, and the report will say so.
- Pilot numbers are small. The pilot's job is to show the test works and to size a full study. Estimating population rates is a job for the full study.
- Participants know errors may be present, which raises vigilance above real-world levels. This is unavoidable in a consented study and is reported as a limitation on every detection figure.

## 10. Versioning and changelog

The protocol and case bank are versioned together. Versions before any data collection are 0.x and may be amended freely, with every amendment dated and reasoned in the changelog. The version in force when the first pilot participant is run is frozen as v1.0. After the freeze, no case, planted error, rubric item or endpoint changes for the cohort being collected; any change becomes a dated v1.1+ amendment and applies only to later cohorts. Every reported result names the exact version it was produced under.

- v0.1, 1 December 2026: initial protocol, pre-data.
- v0.2, 1 December 2026: false-alarm rate added as co-primary endpoint, with a signal-detection summary, following the benchmark-construction review (detection rate alone is gameable at ~50% planted-error prevalence). Pre-data; no other change.
- v0.3, 1 December 2026: §4.5 added: the pilot's assistant is stated explicitly as simulated from prepared answers (no live model, no inference at session time), with the intended-use setting and the no-patient-risk position stated, following the SPIRIT-AI and DECIDE-AI checklist review; versioning and freeze rule stated in this section (v1.0 freeze at the first pilot participant). Pre-data; no other change.
