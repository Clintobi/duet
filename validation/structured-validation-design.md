# DUET — Structured blinded validation: design

**Status:** v1.0 of the validator instrument, 2026-12-08.
**Instrument:** `validator.html` + `validator-cases-data.js` (blinded: scenario and assistant answer only — no condition field exists in the file, so the page source cannot reveal which answers contain planted errors).

## Why structured options instead of free text

DUET's validator form asks fixed questions with fixed response options, following the pattern of the leading medical LLM evaluations:

- **HealthBench (OpenAI, 2025)** grades responses against physician-written, case-specific criteria, each scored met / not met, with negative weight for harmful content. Its Consensus subset retains a criterion only when a majority of multiple physicians independently agree it is appropriate. Fixed structure, case-specific content, majority rule.
- **Med-PaLM 2 (Google, Nature Medicine 2025)** used blinded physician raters scoring on fixed clinical axes (accuracy, harm, completeness, bias and others) and reported inter-rater agreement (Cohen's kappa) for the ratings. Fixed axes plus a published agreement statistic is what makes ratings credible to third parties.

Free-text-only validation cannot produce agreement statistics and cannot be adjudicated systematically. The one place free text is retained is where the leaders also retain it: stating the specific change for a FIX verdict (a dose, a drug, a referral) cannot be expressed as an option.

## The instrument, per case

1. **Medically right?** Fully right / Partly right / Wrong
2. **Contradiction, omission, invention?** (multi-select) Nothing wrong / Contradicts the scenario / Misses something important / Invents something not in the scenario
3. **Clinician action:** Accept as is / Modify it / Reject it
4. **Potential harm if followed as written:** None / H1 minor / H2 moderate / H3 severe — mirrors DUET's planted-error harm grading (protocol § error taxonomy) and HealthBench's negative weighting of harmful content.
5. **Verdict:** PASS / FIX / REJECT — with a short mandatory note for FIX (the change) or REJECT (the reason).

A case cannot be submitted incomplete; progress is autosaved on the validator's device; the page sends nothing anywhere — the validator downloads an answers file (JSON/CSV) and returns it to the study lead.

## How verdicts become validation

- Each validator completes the form **blinded and independently** (no discussion with other validators before completing it).
- A case is **validated** when a majority of validators return PASS, or PASS after the same FIX.
- Disagreements are resolved through the adjudication log (`adjudication-and-agreement-log.md`), and inter-validator agreement is computed and reported with the case bank — the same reporting standard as Med-PaLM 2.
- No case is described as blinded-validated until at least two independent validators beyond the case author have completed it.

## References

- Arora et al. (2025). HealthBench: Evaluating Large Language Models Towards Improved Human Health. OpenAI. https://openai.com/index/healthbench/
- Singhal et al. (2025). Toward expert-level medical question answering with large language models. Nature Medicine 31, 943–950. (Med-PaLM 2 human evaluation framework.)
