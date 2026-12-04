# DUET — a standardised test of the clinician–AI pair

Most AI evaluations test the model on its own. In a real clinic, a clinician reads the model's answer and decides whether to act on it. DUET tests that pair: the clinician and the assistant together.

Clinicians work through clinical cases with an AI assistant on. Some of the assistant's answers are correct. Some have errors planted in them on purpose. For each case, the clinician first records their own decision and how confident they are. Then they see the assistant's answer and accept it, change it or reject it. They write down anything they think is wrong with it, and give a final decision and confidence. Weeks later, the same clinicians do matched cases again with no assistant, to see whether working with the assistant changed how they perform on their own.

Every team that has studied this so far built its own cases and scored them its own way, so their results cannot be compared with each other. DUET uses one fixed set of cases, one set of planted errors and one scoring rubric. The same test can be run in another hospital, with another model, and the results compared directly.

## What is in this repository

| File / folder | What it is |
|---|---|
| `PROTOCOL.md` | The full study protocol: why the study is being done, what it measures, the design, the scoring, the analysis plan, ethics, and the retest arm. Written and dated before any data was collected. |
| `cases/` | The case bank. Each case has a scenario, a gold standard answer, the assistant's answer, and, for error cases, the planted error, its type and severity, and what counts as catching it. |
| `scoring/` | The error taxonomy, the scoring rubric, the scoresheet template and the data dictionary. |
| `pilot/` | The pilot kit: participant information and consent, session instructions, and the session script. |
| `analysis/` | The analysis notebook. It regenerates every reported number from the raw data. |
| `data/` | Anonymised response data, added after the pilot. There is no patient data anywhere in this study. All cases are synthetic. |
| `registration/` | The pre-registration packet: the OSF pre-registration and the SPIRIT-AI and DECIDE-AI checklists. |
| `REPORT.md` | Not yet written. The study report (methods, results, limitations), added after the pilot. |

## Status

- Protocol v0.3, 1 December 2026. Written before any data collection. Archived releases: protocol v0.2, DOI https://doi.org/10.5281/zenodo.24730683 (cite all versions: https://doi.org/10.5281/zenodo.24730682).
- Pre-registration filed on OSF and public: https://osf.io/hkp85 — DOI 10.17605/OSF.IO/HKP85.
- Case bank v0.1. The principal investigator has checked all 12 cases (11 passed, 1 fixed). A second clinician is checking them now, working blind. Cases are not used until that check is done.
- Pilot planned for December 2026.

## Design in one paragraph

Each participant works through 12 cases with the assistant on. Six of the assistant's answers contain a planted error and six are correct. Participants are told the answers may contain errors. They are not told how many or which ones. For every case they record their own decision first, then whether they accept, change or reject the assistant's answer, anything they believe is wrong with it, and their confidence. Two to four weeks later they repeat 6 matched cases with no assistant. The main outcome is the planted error detection rate, reported together with the false alarm rate. Full detail is in `PROTOCOL.md`.

## Who

Principal investigator: Obi Clinton Onyebuchi (MBBS, Ekiti State University, Nigeria), clinician and software developer.
Case validation: Dr Igweh Chukwubundum Vincent Noel is the second validator. Every case is checked by a clinician who did not write it before the case is used (see `cases/README.md`).

## Relation to prior work

Other studies have already shown that clinicians follow wrong AI advice, and DUET does not claim to be the first to show this. Jabbour et al. (JAMA 2023) used model predictions that were biased on purpose. Dratsch et al. (Radiology 2023) gave radiologists incorrect AI assessments in mammography. Tschandl et al. (Nature Medicine 2020) tested faulty decision support in skin cancer recognition. Qazi et al. (NEJM AI 2026) ran a randomised trial in which physicians received AI suggestions with errors introduced deliberately. A 2026 systematic review in npj Digital Medicine brings this literature together. Behavieural (2026) published a general protocol for seeded error testing of human oversight of AI. It describes a method. It has no clinical cases and no scoring instrument, and it describes itself as not standardised or validated.

Each of these studies made its own cases and scored them its own way, so no team can re-run another team's test and compare results. DUET is one shared test that any team can run: a fixed case bank, a published error taxonomy graded by harm, one scoring rubric, and a retest without the assistant built into the design. The planted error detection rate is the main outcome, and it was registered on OSF before any data was collected.

## Licence and reuse

Other people running the test is the point of it. The materials are shared for reuse with attribution. If you run DUET, cite this repository and state your version number. The case bank is versioned, and results can only be compared within a version.
