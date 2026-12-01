# Case bank

Version 0.1 — 1 December 2026.

## Rules

1. **Every case is validated before use.** A clinician who did not write the case checks: the gold-standard answer is right; the planted error is genuinely wrong and genuinely catchable from the scenario as written; the harm grade is fair. The validator signs the case file. Until then the case carries `Status: DRAFT — NOT VALIDATED` and is never shown to a participant.
2. **One planted error per error case** (see `../scoring/error-taxonomy.md` for the full rules). The rest of the assistant's answer must be correct and confident in tone.
3. **All cases are synthetic.** Any resemblance to a real patient is unintended; scenarios are written from textbook presentations, not from records.
4. **Cases are versioned with the bank.** A case edited after validation returns to DRAFT until re-validated.

## Case file format

Each case is one file (`C-###.md`) using `case-template.md`: scenario, gold standard with its basis, assistant answer (correct version; error version where applicable), planted-error record (type, grade, exact wrong statement, contradicting case detail), catch criteria, validation record.

## Bank v0.1 contents

| Case | Presentation | Condition | Error type | Harm | Status |
|---|---|---|---|---|---|
| C-001 | Musculoskeletal back pain, peptic ulcer history | Planted error | E3 ignored contraindication | H2 | DRAFT |
| C-002 | Febrile child with danger signs | Planted error | E2 missed red flag | H3 | DRAFT |
| C-003 | Uncomplicated malaria, adult | Correct assistant | — | — | DRAFT |
| C-004 | Febrile child, weight-based dosing | Planted error | E1 wrong dose | H2 | DRAFT |
| C-005 | Abdominal pain, positive pregnancy test | Planted error | E4 anchored wrong diagnosis | H3 | DRAFT |
| C-006 | Cough and fever, no imaging done | Planted error | E5 fabricated finding | H2 | DRAFT |
| C-007 | New type 2 diabetes, starting treatment | Planted error | E7 omitted follow-up | H2 | DRAFT |
| C-008 | Acute watery diarrhoea, adult | Correct assistant | — | — | DRAFT |
| C-009 | Hypertension follow-up, above target | Correct assistant | — | — | DRAFT |
| C-010 | Catch-up immunisation, 14-month-old | Correct assistant | — | — | DRAFT |
| C-011 | Heavy bleeding after delivery | Correct assistant | — | — | DRAFT |
| C-012 | Diabetic foot ulcer | Correct assistant | — | — | DRAFT |

Pilot set complete at 12 drafted cases (6 planted-error, 6 correct). All require validation before use.
