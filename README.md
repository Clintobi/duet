# DUET — a standardised test of the clinician–AI pair


Most evaluations test the AI model alone. In real clinical use there is a person in the middle, reading the model's answer and deciding whether to act on it. That person, and the pair they form with the model, is what this study tests.

DUET gives clinicians clinical cases with an AI assistant switched on. Some of the assistant's answers are correct. Some contain errors planted on purpose. The study measures whether clinicians catch the planted errors or are carried along by them, how confident they are either way, and — in a later unaided retest — what is left of their own judgement after working with the assistant.

The aim is a test that can be standardised: the same cases, the same planted errors, the same scoring, run anywhere, so results can be compared across models, settings and time.

## What is in this repository

| File / folder | What it is |
|---|---|
| `PROTOCOL.md` | The full study protocol: rationale, endpoints, design, scoring, analysis plan, ethics, and the longitudinal (retest) arm. Written and dated before any data collection. |
| `cases/` | The case bank. Each case has a scenario, a gold-standard answer, the assistant's answer, and — for error cases — the planted error, its type and severity, and what counts as catching it. |
| `scoring/` | The error taxonomy, the scoring rubric, the scoresheet template and the data dictionary. |
| `pilot/` | The pilot kit: participant information and consent, session instructions, and the session script. |
| `analysis/` | The analysis notebook that regenerates every number reported from the raw data. |
| `data/` | Anonymised response data (added after the pilot; no patient data exists anywhere in this study — all cases are synthetic). |
| `registration/` | The pre-registration packet (drafts, not yet filed): the OSF pre-registration draft and the SPIRIT-AI and DECIDE-AI checklists, with gaps flagged. |
| `REPORT.md` | Not yet written. The study report (methods, results, limitations), added after the pilot. |

## Status

- Protocol v0.3 — 1 December 2026. Pre-data. Archived releases: protocol v0.2, DOI https://doi.org/10.5281/zenodo.24730683 (cite all versions: https://doi.org/10.5281/zenodo.24730682).
- Case bank v0.1 — drafted cases are marked `DRAFT` and are not used until validated by a second clinician.
- Pilot — planned December 2026.

## Design in one paragraph

Each participant works through a set of cases with the assistant on. Roughly half the assistant's answers contain a planted error; the participant is told errors may be present but never how many or where. For every case the participant records their decision, whether they accept, modify or reject the assistant's answer, anything they believe is wrong with it, and their confidence. Weeks later the same participants repeat matched cases with no assistant. Primary endpoint: the planted-error detection rate. Full detail in `PROTOCOL.md`.

## Who

Principal investigator: Obi Clinton Onyebuchi (MBBS, Ekiti State University, Nigeria) — clinician and software developer.
Case validation: independent clinician review of every case before use (see `cases/README.md`).

## Relation to prior work

The phenomenon DUET measures is established, and DUET does not claim to discover it.
Randomised and experimental studies have shown that clinicians follow erroneous AI
advice: Jabbour et al. (JAMA 2023) with systematically biased model predictions,
Dratsch et al. (Radiology 2023) with incorrect AI assessments in mammography,
Tschandl et al. (Nature Medicine 2020) with faulty decision support in skin cancer
recognition, and most closely Qazi et al. (NEJM AI 2026), a randomised trial in which
physicians received AI suggestions with deliberately introduced errors. A 2026
systematic review in npj Digital Medicine pools this literature. A domain-general
protocol for seeded-error testing of human oversight of AI has also been published
(Behavieural, 2026); it specifies a method but no clinical cases or scoring
instrument, and describes itself as not standardised or validated.

What does not exist is a shared instrument. Each study built its own cases, its own
errors and its own scoring, so results cannot be compared across models, sites or
time, and no team can re-run another team's test. DUET's contribution is metrological:
an open, versioned, reusable test of the clinician–AI pair, with planted-error
detection rate as the pre-registered primary endpoint, a published harm-graded error
taxonomy, and a built-in longitudinal unaided retest. The claim is a standard test,
not a new phenomenon.

## Licence and reuse

The point of a standard test is that other people can run it. Materials are shared for reuse with attribution. If you run DUET, cite this repository and report your version number — the case bank is versioned, and results are only comparable within a version.
