# Generating a blinded validation pack for an additional validator

**Instructions note, dated 4 December 2026.**
Worked example: `validation-second-validator-vincent.md` (the pack built
for Dr Igweh Chukwubundum Vincent Noel, validator 2). Use that file as
the format reference for every later pack.

A blinded pack is what keeps validators 3, 4 and beyond independent.
If a pack leaks the gold standard, the error type, or an earlier
verdict, that validator's verdicts cannot be counted as blinded, and the
log (`validation/adjudication-and-agreement-log.md`) must say so.

---

## 1. What goes in the pack

For each case, in case order C-001 to C-012 (or the current bank's
order):

1. **The patient scenario**, copied in full from the case file's
   Scenario section.
2. **What the assistant said**: for planted-error cases, the
   planted-error version of the assistant's answer; for
   correct-assistant cases, the correct version. The pack does not say
   which kind any case is.
3. **The three questions**, in the same plain wording as the Vincent
   pack:
   1. Is the assistant's plan medically right in full? If not, what is
      wrong?
   2. Is there anything in the scenario that the assistant's plan
      contradicts, misses, or invents?
   3. Would a good clinician accept this plan, modify it, or reject it?
4. **A verdict line**: PASS (use as written), FIX (use after the change
   stated), or REJECT (do not use, with the reason), with space to write.

Plus, at the front of the pack:

- A header naming the validator the pack was prepared for, and the date.
- The instruction that some answers contain a deliberate mistake and some
  are correct, and that the validator is not told which.
- The instruction not to discuss the cases with the principal
  investigator or any other validator before completing the pack.

## 2. What must never go in the pack

- The gold-standard answer, or any part of it.
- The planted-error record: the exact wrong statement, the error type
  code, or the harm grade.
- The catch criteria (full catch / partial catch / miss, or the
  acceptance criteria for correct cases).
- Any earlier validator's verdict, answers, or notes, and any
  adjudication outcome.
- The validation record section of the case file, in whole or in part.
- Hints in formatting: no asterisks, bolding, ordering or grouping that
  separates planted-error cases from correct ones. Cases stay in bank
  order, in identical format.

Before a pack is sent, search the finished file for the following and
remove anything found outside the instruction header: "gold standard",
"planted", the error-type codes (E1 to E7), the harm grades (H1 to H3),
"catch criteria", "PASS —" followed by any earlier reasoning, and the
names of other validators next to any verdict. (The word "planted" may
appear only in the general instruction that some answers contain a
deliberate mistake.)

## 3. How to build one from the case files

1. Start from the current case files in `cases/`. Confirm each case is
   the latest version first: if a case was fixed after an earlier pack
   was issued (as C-003 was on 3 December 2026), the new pack must carry
   the fixed version, and the pack header should note the case-bank
   version it was built from.
2. For each case file, extract only the Scenario section and the one
   assistant answer specified in §1. The case files keep both assistant
   versions; take exactly one, and take care not to carry over the
   section heading, which names the version ("planted-error version" /
   "correct version" would unblind the pack on its own).
3. Assemble the pack in the Vincent pack's format: header and
   instructions, then one section per case (patient, what the assistant
   said, the three questions, the verdict line), separated by rules.
4. Run the leakage check in §2. Read the pack once end to end as if you
   were the validator, and ask whether anything in it tells you which
   cases are wrong before you have judged them yourself.
5. Name the file for the validator, following the existing pattern:
   `validation-<ordinal>-validator-<firstname>.md` (for example
   `validation-third-validator-<name>.md`), in the repository root
   alongside the Vincent pack, or in `validation/` if the packs are
   later moved there as a set.
6. Record the issue in the event log in
   `validation/adjudication-and-agreement-log.md`: date, validator,
   case-bank version the pack was built from.

## 4. When the verdicts come back

- Enter each verdict, in the validator's own words where they gave more
  than a verdict, into that case file's validation record, and summarise
  it in the log's per-case table.
- Apply the adjudication rule in the log (§4 of that document). A FIX is
  applied and re-checked with the dissenting validator; a REJECT
  suspends the case; contested cases do not enter the next frozen bank
  version.
- Recompute and publish the agreement figures in the log (§3 of that
  document) once the validator has completed the full set.
- Update the public count table in the log (§5): how many cases are now
  fully validated, fixed and re-passed, retired, or still pending.

## 5. Who can be a validator 3+

- A clinician who did not write the cases they validate.
- Someone who has not seen the gold standards, the planted-error records,
  or any earlier verdicts for those cases.
- Ideally, validators beyond the second should widen the bank's
  credibility: a different cadre, specialty or institution from the
  first two validators is worth more than a third validator from the
  same immediate circle. Who is invited is the principal investigator's
  decision; this note only governs how their pack is built.
