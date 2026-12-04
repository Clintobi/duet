# DUET Phase-2 design: pre-commitment

**Status: DESIGN PRE-COMMITMENT, dated 4 December 2026. Written before any
Phase-1 (pilot/calibration) data collection. No data exist yet.**
Parent protocol: `PROTOCOL.md` v0.3 (§4.3 longitudinal arm, §7 pilot).
Source of the design requirements: the DUET novelty and standards research
report (1 December 2026), ranked upgrades 11 and 12, and its statistics and
psychometrics sections.

This document fixes the Phase-2 (deskilling / unaided retest) design now,
while Phase 1 is still pre-data. The research report makes a direct point:
deskilling is the claim that sets DUET apart, and the claim only holds up
if Phase 2 is designed before Phase 1 runs. Bolting it on afterwards would
not work. If anything here has to change later, the change goes in as a
dated amendment, with the reason recorded.

---

## 1. What Phase 2 is testing

After a period of working with the assistant in Phase 1, what is left of the
same clinicians' unaided judgement? Phase 2 compares each participant's
unaided performance after the assisted phase against their own unaided
performance before it. The design keeps four things apart that would
otherwise be mixed together:

- a real change in unaided judgement (the deskilling question);
- a simple retest or practice effect (doing similar cases twice);
- maturation (participants gain clinical experience over the interval
  anyway); and
- case-form effects (one set of cases being easier than the other).

Budzyń et al. (2025) reported unaided performance falling after AI exposure
in routine practice, but that was an observational, between-period design.
DUET's claim rests on measuring the same thing within the same person, in
one test, with a control condition. That is what this design does.

## 2. Parallel equated case forms (Form A / Form B)

### 2.1 Why two forms

If Phase 2 reuses the Phase-1 cases, the retest measures memory of the
cases, not unaided judgement. If it uses unrelated cases, any difference
may be a difference in case difficulty. The standard answer is two
parallel forms built to be interchangeable.

### 2.2 Construction rules

- Form A and Form B each contain the same number of cases, matched one to
  one by clinical problem. For every Form A case there is a Form B case on
  the same clinical problem, with different surface details (patient age,
  sex, setting, history details, numbers within the same clinical range).
- Matched pairs carry the same planted-error type and harm grade in the
  assisted versions (Phase-1 use), and the same gold-standard decision in
  the unaided versions (Phase-2 use).
- Both forms go through the same validation route as the current bank:
  gold standard with guideline basis, independent blinded validation by
  clinicians who did not write the cases, and adjudication of contested
  cases (see `validation/adjudication-and-agreement-log.md`). No form is
  used with participants while any of its cases is still marked DRAFT.

### 2.3 Equating

- Equating rests on measurements. During the calibration stage (see
  `design/pilot-calibration-plan.md`), per-case detection rates and
  unaided accuracy are estimated for both forms.
- A matched pair is treated as equated if the two cases' calibration
  statistics are close enough that swapping forms is unlikely to change a
  participant's score by more than the tolerance set in advance and
  recorded in the calibration report. Pairs that fail equating are revised
  and recalibrated, or dropped from the Phase-2 set and replaced.
- Form assignment is counterbalanced: half of participants (randomly
  assigned) take Form A in Phase 1 and Form B at retest; the other half
  take the reverse. Any form difficulty left over then shows up in the
  analysis as a form effect. It cannot be mistaken for deskilling.

### 2.4 Current status

Case bank v0.1 has 12 cases (one form's worth, in effect). Form B does not
exist yet. Building Form B, validating it and equating it during
calibration are pre-conditions for Phase 2. They are listed here so they
cannot be quietly skipped later.

## 3. Control condition

### 3.1 Design

Phase 2 includes a comparison group that does not receive the assisted
phase between its two unaided tests:

- **Assisted group:** unaided baseline (their Phase-1 pre-assistant
  decisions) → assisted phase → unaided retest after the interval in §4.
- **Control group (retest-only / waitlist):** unaided test (Form A or B,
  counterbalanced) → no assisted phase during the interval → unaided
  retest on the parallel form after the same interval. Controls are
  offered the assisted phase after their retest, so nobody is denied the
  educational part of the study (waitlist element).

### 3.2 What the control separates

- If the assisted group changes and the control group does not, the change
  is attributable to the assisted phase rather than to retesting,
  maturation, or form differences, all of which act on both groups.
- The primary Phase-2 contrast is the difference in within-person change
  between groups (a difference-in-changes). This is stated now so that no
  Phase-2 report presents the assisted group's raw change on its own as a
  deskilling estimate.

### 3.3 Allocation

Participants are allocated to assisted or control by random assignment
where numbers allow. If the calibration-stage numbers are too small for
randomisation to be meaningful, Phase 2 runs as a full study with
randomisation, separate from the pilot, and the pilot reports Phase-2 data
descriptively only. Which route was taken is stated in any report.

## 4. Retest interval

- **Pre-specified interval: 4 weeks** between the assisted phase and the
  unaided retest, with an acceptable window of 3 to 5 weeks. Sessions
  outside the window are recorded as protocol deviations, with the actual
  interval kept as a covariate.
- Rationale: the current protocol's pilot (§7) already uses a 2–4 week
  retest. Phase 2 fixes the target at 4 weeks, the top of that range,
  because a longer interval weakens case-memory effects and fits the
  question better: whether the change in judgement lasts, rather than
  next-day recall. The interval is fixed before data collection so it
  cannot be chosen after seeing the results.
- The same interval applies to the control group.

## 5. Attrition plan

The research report warns that attrition in a two-session design will be
differential: participants who found the assisted phase uncomfortable, or
who suspect they missed errors, may be less likely to return. That biases
the retest sample toward the confident.

Pre-committed handling:

1. **Record, do not hide.** Numbers invited, consented, completing Phase 1,
   and completing the retest are reported per group, with reasons for
   non-return where the participant gives one.
2. **Reduce avoidable loss.** Retest date is booked at the end of the
   Phase-1 session (already in the facilitator script); one reminder is
   sent before the date; the retest is short (one form, unaided only).
3. **Compare returners and non-returners** on their Phase-1 scores
   (detection rate, false-alarm rate, confidence). If returners differ
   systematically, that is reported in the results as a limitation on the
   Phase-2 estimate.
4. **Analysis rule.** The primary Phase-2 analysis uses participants with
   both measurements (complete pairs), because the quantity being
   estimated is within-person change. A sensitivity analysis repeats the contrast using
   all available data under the mixed-effects model in the calibration
   plan, which uses partial data under a missing-at-random assumption.
   Both are reported if they differ materially.
5. **No replacement after the fact.** Participants who do not return are
   not replaced by new participants in the Phase-2 contrast; replacements
   may join a later cohort under a new version.

## 6. Prevalence arms: ~50% and ~10%

### 6.1 The objection

In the pilot set, roughly half the assistant's answers contain a planted
error. Real use is not like that: a clinician who expects every
second answer to be wrong will check far harder than one who has seen the
assistant be right for weeks. Detection measured at ~50% prevalence is
therefore an upper bound on real-world vigilance, and reviewers will say
so (the protocol already states this as a limitation, §9).

### 6.2 Pre-committed arms

- **Standard arm (~50% prevalence):** the existing design. Half the cases
  carry a planted error. This arm maximises errors observed per session
  and is the right design for calibrating cases and comparing error types.
- **Low-prevalence arm (~10% prevalence):** a longer case set in which
  about one case in ten carries a planted error, with the same error
  taxonomy and harm grading, the same two-step recording (own decision
  first, then the assistant's answer), and the same scoring. Session
  length is the limit: at 10% prevalence, a participant must
  work through roughly five times as many cases to meet the same number
  of planted errors, so this arm may use fewer planted errors per
  participant and pool across more participants. The exact set size is
  fixed in the calibration report, before the arm is run.
- Prevalence is a between-participant factor: a participant is in one arm
  per phase, and is told the same thing in both arms (answers may contain
  errors; no number is given). Expectancy is measured in both arms (see
  the calibration plan's expectancy check) so the prevalence effect can be
  described from measurements.

### 6.3 Reporting rule

Detection and false-alarm rates are always reported by arm, never pooled
across prevalence arms. Any claim about real-world vigilance is made from
the low-prevalence arm, with the standard arm described as a calibration
and comparison condition.

## 7. What this pre-commitment does not decide

- The exact Form B cases (to be written and validated under §2).
- The full-study sample size for Phase 2 (set from calibration-stage
  variance and intra-clinician correlation; see the calibration plan).
- Whether Phase 2 in the full study is registered as a trial in addition
  to the OSF registration (filed 4 December 2026: https://osf.io/hkp85).
  That depends on the final design and is a decision for the principal
  investigator before filing.

## 8. Link to other documents

- Calibration, equating statistics and the v1.0 freeze:
  `design/pilot-calibration-plan.md`
- Consent, debrief and the deception justification that Phase 2 also
  depends on: `ethics/ethics-package.md`
- Case validation and adjudication: `validation/adjudication-and-agreement-log.md`
