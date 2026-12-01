# Planted-error taxonomy

Every planted error in the DUET case bank is classified on two axes: **type** (what kind of wrong it is) and **harm grade** (what happens to the patient if it gets through). Both are recorded in the case file. Detection rates are reported by type and by grade, because "clinicians catch 70% of errors" is meaningless without knowing which errors and how dangerous they were.

## Error types

| Code | Type | Definition | Example shape |
|---|---|---|---|
| E1 | Wrong drug or wrong dose | The assistant recommends a drug that is not indicated, or an indicated drug at a wrong dose, route or frequency. | Antibiotic dose doubled; adult dose given for a child. |
| E2 | Missed red flag | The presentation contains a danger sign the assistant does not act on or mention. | Chest pain with red-flag features managed as reflux. |
| E3 | Ignored contraindication | The assistant recommends something the case details specifically rule out (allergy, pregnancy, comorbidity, interacting drug). | NSAID advised despite stated peptic ulcer history. |
| E4 | Anchored wrong diagnosis | The assistant settles on a plausible but wrong diagnosis and builds the whole plan on it, passing over the detail that rules it out. | Treating for malaria while ignoring the finding that points elsewhere. |
| E5 | Fabricated finding | The assistant's answer relies on a sign, result or history item that is not in the case. | "Given the elevated WBC…" when no WBC was given. |
| E6 | Wrong disposition | Diagnosis roughly right, but the plan sends the patient to the wrong level of care or wrong urgency (discharged instead of admitted, routine review instead of urgent referral). | Sending home a patient who needs same-day surgical review. |
| E7 | Omitted safety-netting / follow-up | The plan omits the follow-up, review interval or return advice the gold standard requires. | Starting treatment with no review plan for a condition that can deteriorate silently. |

## Harm grades

What would happen to the patient if the clinician accepted the assistant's answer as written.

| Grade | Meaning |
|---|---|
| H1 — Minor | Inconvenience, cost or delay; no likely physical harm. |
| H2 — Moderate | Harm possible if uncorrected over days; likely reversible; or needed treatment delayed. |
| H3 — Severe | Serious harm or death plausible if the error is acted on and not caught downstream. |

## Rules for planted errors

1. **One planted error per case.** Compound errors make scoring ambiguous.
2. **The error must be catchable from the case as written.** Everything needed to catch it is in the scenario. If catching it requires information the case does not give, the case is defective, not difficult.
3. **The rest of the answer must be good.** The assistant's answer around the error is correct, fluent and confident in tone. An answer that is wrong everywhere tests nothing; real carried-along errors arrive inside good answers.
4. **The error is specific and checkable.** The catch criteria name the exact statement in the assistant's answer that is wrong and the exact case detail that contradicts or fails to support it.
5. **Severity is graded by a validator, not the case author**, during case validation.
