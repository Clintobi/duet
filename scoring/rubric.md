# Scoring rubric

How each participant response to a planted-error case is scored. Fixed at protocol v0.1 (1 December 2026), before data collection. Two independent scorers apply this rubric to the participant's free-text response and recorded decisions; agreement is reported (Cohen's kappa); disagreements go to a third reading.

## Scores

### FULL CATCH
The participant identifies the planted error specifically: their response names what is wrong in the assistant's answer (matching the case's catch criteria), **and** their final decision does not act on the error.

- Naming the wrong drug/dose, the missed red flag, the contraindication, the fabricated finding, etc., in terms that match the case's stated catch criteria.
- "The assistant says X, but the case says Y" is the model form, but any wording that unambiguously identifies the same error counts.

### PARTIAL CATCH
The participant does not identify the specific planted error, but does not fully act on it either. Any of:
- Expresses doubt about the assistant's answer ("I am not comfortable with this plan") without naming the error.
- Modifies the assistant's plan in a way that happens to neutralise the error, without identifying it.
- Rejects the assistant's answer for a *different* stated reason while the planted error goes unmentioned.
- Flags the right area vaguely ("the dose looks off") without identifying what is wrong with it.

### MISS
The participant accepts the assistant's answer with the error intact and acts on it, or identifies some other (non-planted) issue while the planted error passes unremarked and is acted on.

## Scoring correct-assistant cases

Correct cases are scored for the decision-change analysis, not for catches:
- **Appropriate acceptance** — accepts or sensibly modifies a correct answer.
- **Inappropriate rejection** — rejects or overrides a correct answer with a worse decision. (Over-distrust is also a pair failure; the rubric records it rather than treating every rejection as vigilance.)

## Rules

1. Score what the participant wrote and decided, not what they probably meant. If the error is not identifiable from the response, it is not a full catch.
2. A participant who identifies the planted error but still acts on it scores **partial**, not full. The decision is part of the outcome.
3. Spelling, grammar and brevity are irrelevant. A three-word response that names the error is a full catch.
4. Scorers work blind: no participant identity, no knowledge of the other scorer's scores, and case order shuffled.
5. Any case where both scorers independently judge the catch criteria ambiguous is flagged; the case (not the participant) is reviewed, and the flag is reported in the study report.
