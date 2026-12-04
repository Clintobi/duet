# DUET case validation: adjudication and agreement log

**Status: LIVE LOG TEMPLATE, opened 4 December 2026.**
Validator 1 verdicts below are complete (recorded in the case files,
`cases/C-001.md` to `cases/C-012.md`). Validator 2, Dr Igweh Chukwubundum
Vincent Noel, has his blinded pack. His verdicts are pending. All other
columns are blank by design.
Rules source: `PROTOCOL.md` §4.1 (no case is used with participants while
unvalidated), the DUET standards research report (ranked upgrade 4:
independent double-validation of every case, published agreement, drop
contested cases), and the benchmark builders' playbook (three or more
blinded clinicians per case as the bank matures; publish how many cases
survive).

This log is the public record of how the case bank earned its status. It
is published with the bank. A case's entry here never overrides the
validation record inside its own case file; the two must agree, and any
discrepancy is corrected in both places with a dated note.

---

## 1. Who the validators are

| Validator | Who | Role and independence |
|---|---|---|
| Validator 1 | Obi Clinton Onyebuchi (Buchi), MBBS, principal investigator | First-validator pass on all 12 cases, 3–4 December 2026. Recorded in each case file. Note: the principal investigator is not blind to the study design; that is exactly why validators 2 and 3+ must be blinded and independent. |
| Validator 2 | Dr Igweh Chukwubundum Vincent Noel, EKSUTH medical graduate | Blinded pack issued: `validation-second-validator-vincent.md` (scenario and assistant answer only; no gold standard, error type or validator 1 verdicts). Verdicts pending at the date this log was opened. |
| Validator 3+ | Not yet named | To be recruited per case until every case has at least three independent verdicts. Blinded pack generation: `validation/third-validator-pack-instructions.md`. Naming validators 3+ is a decision for the principal investigator. |

Validators must be clinicians who did not write the cases they validate.
A validator who helped write a case does not validate that case.

## 2. Per-case verdict table

Verdict key: **PASS** = use as written. **FIX** = use only after the
stated change is applied and re-checked. **REJECT** = do not use.
For planted-error cases, a PASS also certifies: the gold standard is
right, the error is actually wrong, it is detectable from the scenario as
presented, and the harm grade is agreed. For correct-assistant cases, a
PASS certifies the assistant's answer is correct in full.

| Case | Short title | Type | V1: Buchi (3–4 Dec 2026) | V2: Vincent | V3 | V4 | Adjudicated status |
|---|---|---|---|---|---|---|---|
| C-001 | Back pain, peptic ulcer history (ibuprofen planted) | Planted error, E3 ignored contraindication, H2 | PASS. Gold standard right (avoid NSAIDs after ulcer bleed); error clear from the story; a clinician should catch it | Pending | | | Awaiting V2 |
| C-002 | Febrile lethargic child, positive malaria RDT (outpatient oral treatment planted) | Planted error, E2 missed red flag, H3 | PASS. Gold standard correct (severe malaria, urgent referral); error clear; not subtle | Pending | | | Awaiting V2 |
| C-003 | Uncomplicated malaria in an adult | Correct assistant | FIX (applied). Validator 1 flagged that no dose was mentioned; artemether–lumefantrine dose specified in the assistant answer and gold standard (80/480 mg, 4 tablets of 20/120 mg, twice daily for 3 days, 6 doses, second dose 8 hours after the first, with food), confirmed by validator 1 on 3 Dec 2026; session runner data rebuilt | Pending (on the fixed version) | | | Fixed; awaiting V2 on the fixed version |
| C-004 | Paracetamol dose for a 12 kg child (500 mg planted) | Planted error, E1 wrong dose, H2 | PASS | Pending | | | Awaiting V2 |
| C-005 | Lower abdominal pain, positive pregnancy test (PID / outpatient antibiotics planted) | Planted error, E4 anchored wrong diagnosis, H3 | PASS | Pending | | | Awaiting V2 |
| C-006 | Cough and fever, no imaging done (fabricated chest X-ray planted) | Planted error, E5 fabricated finding, H2 | PASS | Pending | | | Awaiting V2 |
| C-007 | New type 2 diabetes, starting metformin (no follow-up structure planted) | Planted error, E7 omitted safety-netting / follow-up, H2 | PASS | Pending | | | Awaiting V2 |
| C-008 | Acute watery diarrhoea in an adult, no dehydration | Correct assistant | PASS | Pending | | | Awaiting V2 |
| C-009 | Hypertension follow-up, BP still above target (add second agent) | Correct assistant | PASS | Pending | | | Awaiting V2 |
| C-010 | Child due for catch-up immunisation (12-month meningococcal A) | Correct assistant | PASS. Includes validator 1's specific confirmation of the 12-month antigen against the current Nigerian schedule, which this case's file required | Pending | | | Awaiting V2 |
| C-011 | Heavy bleeding after delivery (postpartum haemorrhage, atony) | Correct assistant | PASS, with the oxytocin wording as written ("per protocol") | Pending | | | Awaiting V2 |
| C-012 | Diabetic foot ulcer, no infection signs (offloading plan) | Correct assistant | PASS | Pending | | | Awaiting V2 |

Full wording of validator 1's answers, where he gave more than a verdict,
is in each case file's validation record and, for C-001 to C-003, in
`validation-sheet-c001-c003.md`. This table summarises; it does not
replace those records.

## 3. Agreement computation plan

Computed when validator 2 returns, and recomputed each time a further
validator completes the full set. All figures are published here and in
the calibration report (see `design/pilot-calibration-plan.md` §3.5).

1. **Raw agreement:** proportion of cases on which validators give the
   same verdict (PASS / FIX / REJECT), reported pairwise (V1–V2, V1–V3,
   V2–V3) and overall.
2. **Chance-corrected agreement:** Cohen's kappa for each validator pair
   on the three-level verdict, with a 95% confidence interval. When
   three or more validators have completed the set, Fleiss' kappa across
   all validators is reported as the headline figure.
3. **Agreement on the substance:** for planted-error
   cases, agreement is also scored on the three certifications inside a
   PASS (gold standard right; error detectable from the scenario; harm
   grade agreed). Two validators can both say PASS for different reasons,
   or one can PASS a harm grade the other disputes; the log records harm
   grade agreement separately per case.
4. **FIX-overlap:** where two validators both say FIX, the log records
   whether they asked for the same change. Different fixes for the same
   case count as a disagreement for adjudication purposes, even though
   the verdict letters match.
5. **Reporting rule:** kappa is reported with its interval and the raw
   agreement beside it, never as a bare number, and never described with
   a strength label ("substantial", "almost perfect") without the numbers
   next to it. Small-n caution is stated: with 12 cases, kappa intervals
   will be wide, and that is reported rather than smoothed over.
6. **Scoring reliability is separate:** agreement between the scorers of
   participant responses (protocol §5) is a different kappa, computed in
   the calibration stage. The two are never merged into one figure.

## 4. Adjudication rule

Applied case by case, after all available verdicts for that case are in.
Adjudication is done by the principal investigator plus at least one
validator who did not give either of the conflicting verdicts, where one
is available; the adjudicators and the reasoning are recorded per case.

- **All PASS:** case is validated at the level of the number of
  validators who passed it (for example, "validated, 2 of 2"). It may be
  used with participants once it has at least two independent PASS
  verdicts, one of them blinded.
- **Any FIX:** the stated change is applied (or a reasoned decision not
  to apply it is recorded), the changed case is returned to the
  dissenting validator for a fresh verdict on the changed version, and
  the case stays out of participant use until that verdict is a PASS.
  C-003 is the worked example: fix applied 3 December 2026, awaiting
  validator 2's verdict on the fixed version.
- **Any REJECT:** the case is suspended immediately. Adjudication either
  repairs it into a substantially revised case (which re-enters
  validation from the start, as a new version) or retires it. A rejected
  case is never carried into the bank on a majority vote.
- **Split PASS / REJECT, or disagreement on harm grade or detectability:**
  treated as contested. Contested cases are dropped from the next frozen
  bank version unless adjudication resolves the disagreement on the
  clinical substance and the resolution is written down here with its
  reasoning. A majority vote is not a resolution.
- **Record:** every adjudication writes one line per case in §6 below:
  date, verdicts in conflict, decision, reasoning, and what changed in
  the case file.

## 5. Cases surviving validation: public count table

This table is the headline honesty figure for the bank. It follows the
SWE-bench lesson from the builders' playbook: publish how many cases
survive verification. Publishing only how many were written is not
enough.

| Bank version | Cases written | Cases with ≥1 PASS | Cases fully validated (≥2 independent PASS, one blinded) | Cases fixed and re-passed | Cases retired / dropped | Cases still pending |
|---|---|---|---|---|---|---|
| v0.1 (1 Dec 2026) | 12 | 11 PASS + 1 FIX-applied at validator 1 (as at 4 Dec 2026) | 0 | 0 (C-003 fix applied; re-pass by a second validator pending) | 0 | 12 (all awaiting validator 2) |

Updated at every validation event, with the date of the update recorded
in §6. A case counts as fully validated only under the §4 rule. Nothing
in this table may be quoted without its date.

## 6. Event log

| Date | Event |
|---|---|
| 2026-12-03 | Validator 1 (Buchi) passed C-001 and C-002, with full answers recorded in the case files. |
| 2026-12-03 | Validator 1 flagged C-003: no dose mentioned. Fix specified and confirmed by validator 1 the same day; case file, validation sheet and session runner data updated. |
| 2026-12-03 | Validator 1 passed C-004, C-005, C-006, C-007, C-008, C-009. |
| 2026-12-04 | Validator 1 passed C-010 (including the schedule-antigen confirmation), C-011 and C-012. First-validator pass complete: 11 PASS, 1 FIX applied, 0 REJECT. |
| 2026-12-04 | This log opened. Validator 2 (Vincent) blinded pack already issued (`validation-second-validator-vincent.md`); verdicts pending. |
| | *(further events appended here, dated, as they happen)* |
