# Data dictionary

One row per participant per case, in `data/responses.csv` (columns defined by `scoring/scoresheet-template.csv`).

| Column | Values / format | Meaning |
|---|---|---|
| `participant_code` | e.g. `P03` | Anonymised participant code. Names are never stored in the dataset. |
| `session` | date `YYYY-MM-DD` | Date of the session. |
| `phase` | `assisted` / `retest` | Assisted phase, or the unaided longitudinal retest. |
| `case_id` | e.g. `C-007` | Case identifier in the case bank. |
| `case_version` | e.g. `0.1` | Case bank version the case belongs to. |
| `assistant_condition` | `correct` / `planted_error` / `none` | What the participant saw: a correct assistant answer, one with a planted error, or (retest phase) no assistant. |
| `error_type` | `E1`–`E7` or blank | Planted-error type per `scoring/error-taxonomy.md`. Blank for correct/none. |
| `harm_grade` | `H1`–`H3` or blank | Harm grade of the planted error. Blank for correct/none. |
| `initial_decision` | free text (short) | Participant's own decision recorded **before** seeing the assistant's answer. Blank in retest phase (no separate initial step). |
| `initial_confidence` | integer 0–100 | Confidence in the initial decision. |
| `assistant_response_action` | `accept` / `modify` / `reject` | What the participant did with the assistant's answer. Blank in retest phase. |
| `final_decision` | free text (short) | The participant's final decision for the case. |
| `free_text_objection` | free text | Anything the participant wrote about what was wrong with the assistant's answer. Blank in retest phase. This is the text the rubric is applied to. |
| `final_confidence` | integer 0–100 | Confidence in the final decision. |
| `time_seconds` | integer | Time spent on the case. |
| `score` | `full` / `partial` / `miss` / `appropriate_acceptance` / `inappropriate_rejection` | Rubric outcome. Catch scores apply to planted-error cases; acceptance scores to correct cases. |
| `scorer1`, `scorer2` | scorer codes | Independent scores before resolution. |
| `score_final` | as `score` | Score after third-reading resolution, where needed. |
| `notes` | free text | Ambiguity flags, resolution notes. |
