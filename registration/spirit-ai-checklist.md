# SPIRIT-AI checklist — DUET protocol mapping (DRAFT)

Prepared 1 December 2026 against PROTOCOL.md v0.2.

SPIRIT-AI is the AI extension of the SPIRIT 2013 protocol guideline: the items a
protocol for a study evaluating an AI intervention must state. Item descriptions
below are paraphrases by topic; before the protocol is submitted anywhere, check
the wording and numbering against the published SPIRIT-AI checklist
(equator-network.org). Status key: **Met** / **Partial** (addressed but needs
sharpening) / **Gap** (action needed).

| # | SPIRIT-AI asks for | Where DUET stands | Status |
|---|---|---|---|
| 1 | Title identifies the study as evaluating an AI intervention | Title and §1 frame DUET as a test of the clinician–AI pair | Met |
| 2 | Structured summary mentions the AI intervention and its role | Repository README summary does; the protocol has no formal abstract yet | Partial — add a short structured abstract to the protocol before filing |
| 3 | Background: intended use of the AI, and why this evaluation is needed | §1: model-only testing misses carried-along errors and deskilling; intended use (assistant answers read by a clinician before acting) is described | Met |
| 4 | Objectives state whether the study evaluates the AI's performance, the human–AI interaction, or both | DUET evaluates the interaction (the pair), not a live model's performance; §2 questions are pair-level | Met — but see #6: the protocol must say plainly that the pilot's assistant is simulated |
| 5 | Eligibility criteria for participants | §4.4: clinicians and final-year students in clinical training/practice, consent required; prior AI use recorded, not an exclusion | Met |
| 6 | The AI intervention specified: name, version, developer | **The pilot's "assistant" is prepared study material (correct and planted-error answer versions written in advance), not a named live model. The protocol does not yet state this in one explicit place.** | **Gap — add an "AI system" paragraph to the protocol: what the assistant is in the pilot, how its answers were produced, and that a live-model arm is future work** |
| 7 | Eligibility/quality criteria for the input data the AI receives | Inputs are the synthetic cases themselves; §4.1 sets case admission rules (gold standard, guideline basis, independent validation, DRAFT marking) | Partial — restate as explicit case inclusion criteria in the new AI-system paragraph |
| 8 | Procedures for acquiring and preparing input data | Cases are presented by the session runner in randomised order; no live data acquisition exists | Met for a simulated design — state this rather than leaving it implicit |
| 9 | Human–AI interaction described: what the user sees, in what order, what they can do | §4.2: unaided decision locked first, then the assistant's answer, accept/modify/reject, free-text objection, final decision and confidence | Met — this is the protocol's strongest section |
| 10 | How the AI's output is interpreted and acted on, and the expertise required of users | Accept/modify/reject against the participant's own judgement; users are clinicians/students (§4.4) | Met |
| 11 | Settings in which the AI is intended to be used | Sessions are facilitated, local (Ekiti); the intended real-world setting (ward/clinic use of LLM assistants in low-resource practice) is implied by §1 but not stated as a setting claim | Partial — add one sentence naming the intended-use setting |
| 12 | Outcomes include AI-specific measures, with errors defined | Endpoints §3: detection rate (primary), false-alarm rate (co-primary), decision change, calibration, retest delta; errors defined by the published taxonomy and harm grades | Met |
| 13 | Sample size rationale, including where AI performance is an outcome | §7: pilot 5–10, feasibility rationale with pre-stated success criteria; no power claim | Met for a pilot — the absence of a power calculation is itself stated, which is what the item wants |
| 14 | Blinding: who is blinded to what | §5: scorers blinded to each other and to identity; §4.2/§8: participants' incomplete disclosure described (told errors may occur; not how many or which) | Met |
| 15 | Statistical methods, including analysis of performance errors | §6: Wilson CIs, descriptive splits by error type and harm grade, kappa for scorer agreement, no significance claims on pilot numbers | Met |
| 16 | Data monitoring and harms: how AI-related errors/harms are watched for, and stopping guidance | No patients and no live system, so direct harm is nil by design; participant-level risk (distress at debrief) is handled by consent + full debrief (§8). Not stated as a monitoring position | Partial — add one explicit line: no patient-facing risk exists in this design; debrief is the harm safeguard |
| 17 | Ethics approval position and dissemination plans | Consent, anonymisation and debrief are specified (§8); results and materials are public by design (repository). **Ethics review position (e.g. EKSUTH) is not yet stated — needs Buchi's decision** | Partial — ethics-review line is the open item |

## Actions this checklist generates

1. Add an "AI system" paragraph to the protocol (covers #6, #7, #8): the pilot's
   assistant is simulated from prepared answers; how those answers were produced;
   case inclusion criteria restated; live-model arm named as future work.
2. Add a structured abstract to the protocol (#2).
3. Add the intended-use setting sentence (#11) and the no-patient-risk monitoring
   line (#16).
4. Buchi to confirm the ethics-review position (#17) — required before the OSF
   registration can be filed honestly.
