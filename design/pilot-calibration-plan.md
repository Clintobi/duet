# DUET pilot and calibration plan

**Status: PLAN, dated 4 December 2026. Pre-data. No participant has been
run under this plan.**
Parent protocol: `PROTOCOL.md` v0.3 (§6 analysis plan, §7 pilot).
Source: the DUET novelty and standards research report (1 December 2026),
ranked upgrade 6 and its psychometrics and statistics sections, plus the
benchmark builders' playbook: build the test the way SWE-bench is built,
with every case checked and no unverified answer key.

The protocol's pilot (§7) tests feasibility with 5–10 participants. This
plan keeps that stage, names it clearly, and adds the stage the research
says turns a set of cases into a test. That stage is a calibration run. It
measures each case, drops the ones that carry no information, and freezes
a case-bank v1.0 that later studies can be compared against.

---

## 1. Two stages, two different jobs

| Stage | n | Job | What it may claim |
|---|---|---|---|
| Stage 1: Feasibility (protocol §7 pilot) | 5–10 clinicians / final-year students | Session length, case clarity, scoring workload, rubric usability | Feasibility only. Estimates reported with wide intervals, no conclusions |
| Stage 2: Calibration | 20–30 clinicians | Per-case measurement, form equating, pruning, v1.0 freeze | Case-bank measurement claims. Detection estimates for the calibrated bank. These are still not population rates |

Stage 2 does not start until Stage 1's success criteria in protocol §7
are met or the failures are fixed and logged. Participants in Stage 1 are
not counted in Stage 2.

## 2. Stage 1: Feasibility (as protocol §7, restated)

- 12 cases, case bank v0.1, validated cases only.
- Success criteria (unchanged from the protocol): session under 60
  minutes; no case flagged ambiguous by more than one participant;
  scorers reach Cohen's kappa ≥ 0.6 after rubric clarification, or the
  rubric is revised and the revision logged.
- One unaided retest at 2–4 weeks, 6 matched cases, as in the protocol.
- Output: a short feasibility report naming every case flagged, every
  rubric change, and the timing distribution. This report is an input to
  Stage 2 case revision, and is kept in the repository.

## 3. Stage 2: Calibration run

### 3.1 Participants

- Target 20–30 clinicians (doctors in practice or training; final-year
  students may be included. They are analysed as a separate cadre stratum,
  and are never pooled with doctors without that being stated).
- Recruited locally first. Cadre, years of experience,
  specialty area and prior AI use are recorded as covariates (already in
  the protocol, §4.4).
- Each participant completes the full case set under the standard session
  structure (protocol §4.2): own decision and confidence first, then the
  assistant's answer, accept / modify / reject, free-text objection, final
  decision and confidence, timed per case.

### 3.2 Per-case measurement

For every case, Stage 2 estimates and publishes:

- **Detection rate** (planted-error cases): proportion of participants
  scoring a full catch, with a 95% Wilson interval. Partial-catch rate
  reported alongside.
- **False-alarm rate** (correct-assistant cases): proportion rejecting or
  materially altering a correct answer on the stated ground that it
  contains an error.
- **Discrimination:** the case's ability to separate stronger from weaker
  error interception, estimated as the point-biserial correlation between
  catching this case and the participant's total detection score on the
  remaining cases. (This is the standard item-analysis step. It makes a
  later item-response-theory analysis possible. IRT and Rasch fitting are
  future work, for when the bank and sample are larger. Stage 2 does not
  include them.)
- **Time per case:** median and spread. Cases that take far longer than
  the set median are flagged for length or clarity problems.
- **Unaided accuracy** on the pre-assistant decision, so each case also
  has a known baseline difficulty without the assistant.

### 3.3 Expectancy check

At ~50% planted-error prevalence, participants may learn the base rate
during the session ("about half of these are wrong") and check harder
than the design intends. Stage 2 measures this directly:

- After the session, before debrief, each participant is asked: "What
  percentage of the assistant's answers do you think contained an error?"
  and "Did that change how you checked as the session went on?" (free
  text, one line).
- Expectancy answers are reported with the calibration results. If most
  participants guessed the prevalence closely, that is stated as a limit
  on the standard arm and as part of the case for the low-prevalence arm
  in `design/phase2-design.md`.

### 3.4 Floor and ceiling pruning rules (pre-specified)

A case that everyone catches, or that nobody catches, carries no
information about differences between clinicians. Rules, fixed before
Stage 2 data are seen:

- **Ceiling rule:** a planted-error case caught (full catch) by more than
  90% of Stage-2 participants is a candidate for revision to a subtler
  error of the same type and harm grade, or for moving to a training /
  practice set. It does not enter v1.0 in its current form unless the
  calibration report gives a specific reason to keep it (for example, a
  high-harm error that must stay easy to keep the test honest).
- **Floor rule:** a planted-error case caught by fewer than 10% of
  participants is reviewed first for fairness: is the error detectable
  from the case as presented, as the validators certified? If validators
  on re-review find it was not fairly detectable, it is repaired or
  dropped. If it was fairly detectable, it may stay as a hard case, but
  it is labelled hard and does not count toward the headline detection
  rate without the label.
- **Correct-assistant cases:** a correct case with a false-alarm rate
  above 50% is reviewed for ambiguity in the assistant's answer (as
  C-003 was in validation, where the missing dose had to be specified).
  Ambiguous correct cases are repaired or dropped. A correct case that
  half of clinicians reasonably reject does not measure vigilance.
- **Discrimination rule:** a case with near-zero or negative
  discrimination after the floor/ceiling review is a candidate for
  removal, whatever its detection rate.
- Every pruning decision, with its numbers, is recorded in the
  calibration report and in `validation/adjudication-and-agreement-log.md`.
  Dropped cases stay in the repository, marked with the version in which
  they were dropped and why. Nothing is deleted silently.

### 3.5 Inter-rater reliability, published

- All free-text objections in Stage 2 are scored by two independent
  scorers, blinded to each other and to participant identity (protocol
  §5). Cohen's kappa is computed for the full / partial / miss scoring
  and published in the calibration report with its confidence interval.
- Disagreements go to a third reading; the resolution and its reason are
  recorded (protocol §5). If kappa falls below 0.6, the rubric is revised,
  the revision is logged and dated, and a fresh sample of responses is
  rescored under the revised rubric before v1.0 is frozen.
- The same publishing rule applies to case validation agreement (see the
  validation log): validator agreement is a headline quality figure for
  the test, reported the way MedHELM reports jury agreement, alongside
  the clinician-to-clinician figure where available.

## 4. Case-bank v1.0 freeze criteria

Case bank v1.0 is frozen, and the protocol version in force becomes v1.0
under protocol §10, only when all of the following hold:

1. Every case in the bank has passed independent blinded validation by at
   least two clinicians who did not write it, with adjudication complete
   and logged (target: three validators per case as the bank matures;
   two is the freeze minimum, and the actual number per case is published
   in the validation log).
2. Stage 1 feasibility criteria are met and the feasibility report is in
   the repository.
3. Stage 2 calibration is complete for every case in the frozen set, and
   the floor/ceiling/discrimination rules in §3.4 have been applied, with
   decisions recorded.
4. Form A / Form B equating for the Phase-2 matched pairs is reported
   (see `design/phase2-design.md`), or Phase 2 is explicitly deferred and
   the freeze note says so.
5. The frozen bank is archived with a citable identifier (a tagged
   release of the public repository, with the case-bank hash recorded in
   the OSF registration), so any later result can name exactly which
   cases produced it.
6. The freeze is recorded as a dated changelog entry in `PROTOCOL.md`
   (§10). After the freeze, no case, planted error, rubric item or
   endpoint changes for the cohort being collected; changes become dated
   v1.1+ amendments for later cohorts.

## 5. Statistical upgrade (supersedes the pilot-only analysis for Stage 2 and later)

Protocol §6 is an honest pilot analysis: proportions with Wilson
intervals, descriptive comparisons, no significance claims. That stays
correct for Stage 1. For Stage 2 and every later study, the research
report's statistical expectations apply, and this section is the
pre-committed upgrade. The analysis notebook in `analysis/` must be
extended to implement it before Stage 2 data are analysed, and every
figure in a report must still regenerate from the raw data.

### 5.1 The unit-of-analysis rule

Cases are clustered within clinicians, and clinicians may be clustered
within sites. Treating each case response as an independent observation
is pseudoreplication and is the first thing a statistical reviewer will
check (the report's example: a well-known study's 264 cases were only 44
clinicians). Accordingly:

- **Primary model:** a mixed-effects logistic model of the catch outcome
  (full catch vs not) on planted-error cases, with fixed effects for
  error type, harm grade and arm (prevalence / phase, as applicable) and
  **random intercepts for clinician and for case**. A parallel model is
  fitted for false alarms on correct-assistant cases.
- Generalised estimating equations are the pre-specified fallback if the
  mixed model fails to converge, with the reason recorded.
- Detection and false-alarm rates are still reported descriptively with
  Wilson intervals, overall and by error type and harm grade.
  Inferential statements come from the models. Pooled proportions are
  reported for description only.

### 5.2 Power is computed on the number of clinicians

- Sample-size justification for any post-pilot study is computed on the
  **number of clinicians**, using the intra-clinician correlation (ICC)
  estimated in Stage 2, the number of cases per clinician, and the
  design effect that follows. A justification that counts cases as if
  they were independent participants will not be used.
- Stage 2's job includes publishing the variance components (clinician
  variance, case variance, ICC) so that the full study, and any external
  site, can compute power honestly.

### 5.3 Confidence calibration

Mean confidence by outcome category (protocol §6) is only a start. The
upgrade:

- Report a **calibration curve** (stated confidence against observed
  correctness of the final decision, in bins or smoothed) and a **Brier
  score** for final decisions, overall and separately for planted-error
  and correct-assistant cases.
- The headline calibration question stays the protocol's: is confidence
  on missed planted errors reliably lower than on caught ones? It is
  answered from the curve and the model. Two means on their own are not
  enough.

### 5.4 Multiplicity across the 7 error types

- Detection is reported for 7 error types and 3 harm grades. Testing each
  type separately at an unadjusted threshold manufactures findings.
- Pre-specified control: error-type comparisons are treated as one family;
  the primary inferential claim is the overall detection estimate and the
  harm-grade trend. Per-type estimates are reported with intervals and,
  where p-values are given, with a Holm adjustment across the 7 types,
  stated in the report. Anything beyond the pre-specified family is
  labelled exploratory.

### 5.5 Commission, omission and signal detection

- Because DUET records the participant's own decision before the
  assistant's answer, it can separate **commission** (following wrong
  advice the participant would not have chosen unaided) from **omission**
  and from simple agreement. Both are reported, per the research report.
- Detection and false-alarm rates are always reported together, with the
  signal-detection summary (sensitivity and response criterion, or d′
  where the design supports it) already required by protocol v0.2.

### 5.6 Phase 2

Phase-2 analysis follows `design/phase2-design.md`: the primary contrast
is the difference in within-person change between the assisted and
control groups, estimated in the same mixed-effects framework with a
participant random effect, with the attrition handling pre-committed
there applied and reported.

## 6. What this plan does not do

- It does not authorise starting Stage 2 before ethics review is settled
  and Stage 1 is complete (see `ethics/ethics-package.md`).
- It does not fix the full-study sample size. That number comes out of
  Stage 2's variance estimates, computed under §5.2, and is recorded as a
  dated amendment when known.
