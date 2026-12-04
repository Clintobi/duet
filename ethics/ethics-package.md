# DUET ethics package

**Status: TEMPLATES AND SUBMISSION OUTLINE, dated 4 December 2026.
DRAFT. Nothing in this package has been submitted to, reviewed by, or
approved by any ethics committee or institutional review board. No
approval exists, and no document in this package may be described as
approved.**
Parent protocol: `PROTOCOL.md` v0.3 (§4.5, §8).
Source: the DUET novelty and standards research report (1 December 2026),
ethics section (ranked upgrade 8), and the consent materials already in
`pilot/consent.md`, which this package extends rather than replaces.

This package exists as a public document for the reason the research
report gives: when several sites run the same test, the bottleneck is
local ethics review at each site. Honest, reusable ethics templates are
a real service to other teams, and publishing them adds credibility.
Each adopting site still needs its own local approval. This package does
not transfer any site's review, substitute for it, or pre-empt it.

---

## 1. The ethical shape of the study, stated plainly

- No patients are involved. No patient data exist anywhere in the study.
  All cases are synthetic, and no planted error can reach real care
  through any pathway in the design.
- Participants are clinicians and final-year medical students. The risks
  are to them, and they are modest but real: time, possible discomfort at
  debrief on being shown errors they missed, and a reputational risk if
  an individual's scores were ever identified. The design treats that
  reputational risk as the main risk to control.
- The study uses incomplete disclosure (a form of deception): participants
  are told that assistant answers may contain deliberate errors, but not
  how many, which cases, or what kinds. Without that, the study cannot
  measure what it exists to measure. Section 5 sets out the justification
  an ethics committee will be asked to accept.
- The study measures a clinician-plus-assistant pair. It does not measure,
  grade, certify or make any claim about an individual participant's
  clinical competence, and its outputs must never be used as if it did
  (see the employer non-use clause, §4.4 and the templates below).

## 2. Authorised deception: the construct decision

The research report notes two different constructs:

- **Naive vigilance:** the participant is not warned that errors may be
  present. This mimics uncritical real-world use but requires withholding
  more information at consent.
- **Cued vigilance (authorised deception):** the participant is told in
  advance that some answers may contain deliberate errors, but not which
  ones, how many, or what kind. Vigilance is measured in someone who
  knows checking is part of the task.

**DUET measures cued vigilance.** That is the design already in the
protocol (§4.2, point 3; §9 states the resulting limitation), and this
package confirms it deliberately: the consent wording in §4.1 and in
`ethics/consent-template.md` authorises the deception in advance. Every
report of a DUET detection rate must therefore describe it as detection
under cued vigilance, an upper bound on uncued real-world vigilance. A
future uncued arm would be a different construct, would need its own
ethics justification, and is not part of this package.

## 3. Principles the templates implement

1. **Minimal risk.** Synthetic cases only, no patients, no clinical
   decisions with real consequences, sessions under an hour.
2. **Authorised, bounded incomplete disclosure.** What is withheld is
   limited to the number, location and kind of planted errors. Everything
   else (purpose, procedures, data handling, rights) is disclosed in
   full before consent.
3. **Full debrief, without exception.** Every participant is shown every
   planted error, including the ones they caught, in a supportive,
   non-punitive framing (see the scripted debrief,
   `ethics/debrief-template.md`).
4. **Post-debrief withdrawal.** After learning the full design at
   debrief, a participant may withdraw their data. The offer is made
   again at debrief, explicitly, not only at consent.
5. **Confidentiality by construction.** Responses are recorded under a
   participant code. The name-to-code link is held separately by the
   principal investigator, is never published, and is destroyed when the
   study's follow-up ends. Published data are anonymised.
6. **Employer non-use.** Individual scores are never released to an
   employer, training institution or regulator, and may not be used for
   credentialing, discipline, appraisal or selection. This is a condition
   of the study, stated to participants before they consent, not a
   courtesy. See §4.4.
7. **New use needs new consent.** If scores are ever proposed for
   training-needs analysis, safety monitoring, or any purpose beyond the
   research described, that is a new use requiring new governance and new
   consent. This is stated in the protocol now, in advance.
8. **Fair treatment of time.** Clinician time is valuable. Whether any
   payment, honorarium or educational credit is offered is a decision for
   the principal investigator and the reviewing committee at each site,
   and whatever is decided is stated in the site's consent form. The
   current pilot materials state there is no payment; that line must not
   be carried into a site's form without being checked for that site.

## 4. Core wording (also issued as standalone templates)

The standalone, copy-ready templates live beside this document:

- `ethics/consent-template.md`: participant information and consent,
  extended from `pilot/consent.md`.
- `ethics/debrief-template.md`: scripted debrief and post-debrief
  withdrawal form.

The clauses below are the ones that matter most. If a site adapts the
templates, these clauses should survive adaptation in substance.

### 4.1 Authorised-deception consent clause

> Some of the assistant's answers in this study contain errors that have
> been put there on purpose by the study team. You are being told this in
> advance. You will not be told how many answers contain errors, which
> ones they are, or what kind of errors they are, because knowing that
> would change the thing the study is measuring. After the session, you
> will be shown every error that was planted, including any in answers
> you accepted.

### 4.2 Debrief commitment clause

> At the end of the session the facilitator will go through every planted
> error with you. Missing an error in this study is expected: the errors
> are designed to be the kind that get through in real practice, and the
> study exists because clinicians of every level of experience miss them.
> The debrief is educational and is not an assessment of you.

### 4.3 Post-debrief withdrawal clause

> After the debrief, when you know the full design of the study, you may
> still withdraw your data, without giving a reason. You can do this at
> the debrief itself, or by contacting the principal investigator within
> 14 days of your session. If you withdraw, your responses are deleted
> and are not used. Once the anonymised dataset has been published,
> individual responses can no longer be identified or removed, and the
> consent form says so plainly.

### 4.4 Employer non-use clause

> Your individual results belong to the study, not to any employer or
> institution. They will never be given to your employer, your training
> institution, or any regulator, in identifiable form, and they may not
> be used for credentialing, discipline, appraisal, promotion or
> selection. Reports from this study describe groups, never individuals.
> If anyone asks the study team for your results, the answer is no, and
> you may quote this clause.

### 4.5 Confidentiality clause

> Your answers are recorded under a code, not your name. The list that
> links names to codes is kept separately by the principal investigator,
> is not published, and is destroyed at the end of the study's follow-up
> period. Published data contain no names and no combination of details
> intended to identify any participant. In a small local sample, perfect
> anonymity cannot be promised, and the consent form does not pretend
> otherwise: it promises that the study team will never report results in
> a way that identifies an individual's performance, and will suppress
> any breakdown small enough to point at a person.

## 5. EKSUTH ethics submission outline

**This is an outline of what would be submitted. It is not a submission,
and no submission has been made. The OSF pre-registration, filed on
4 December 2026 (https://osf.io/hkp85), records the principal
investigator's position: institutional ethics review is not required for
this pilot, because the cases are synthetic, no patients and no patient
data are involved, and participants are clinicians who give written
informed consent. No ethics committee has issued a determination, and
none is claimed.**

A submission to the EKSUTH Health Research Ethics Committee (or the
institution's equivalent body, as the institution directs) would
ordinarily contain:

1. **Cover letter and application form** from the principal investigator
   (Obi Clinton Onyebuchi, MBBS, Ekiti State University), naming the
   study, the sites, and the participant groups.
2. **Full protocol** (`PROTOCOL.md`, current version), including the
   simulated-assistant statement (§4.5), endpoints, session structure and
   versioning/freeze rule.
3. **This ethics package**, including:
   - the minimal-risk justification (§5.1 below);
   - the alteration-of-consent (incomplete disclosure) justification
     (§5.2 below);
   - the consent template and debrief template;
   - the confidentiality and employer non-use provisions.
4. **Participant-facing materials:** participant instructions and the
   facilitator session script (`pilot/`), so the committee sees exactly
   what participants are told, in session, in full.
5. **Instruments:** the case bank in its current validated state, the
   error taxonomy and the scoring rubric (`cases/`, `scoring/`), so the
   committee can inspect the planted errors themselves.
6. **Data management statement:** participant codes, separate storage of
   the name-to-code link, anonymised publication, retention and
   destruction of the link, and the post-debrief withdrawal route.
7. **Investigator documents:** principal investigator's curriculum vitae
   and any co-investigator details the committee requires; declarations
   of funding (none) and conflicts of interest (none), as confirmed by
   the principal investigator.
8. **Phase-2 and calibration addenda:** `design/phase2-design.md` and
   `design/pilot-calibration-plan.md`, so the committee reviews the
   retest, control condition and prevalence arms as part of the design,
   not as later surprises.
9. **Any administrative requirements** the institution specifies (fees,
   number of copies, institutional approvals from participating
   departments), to be confirmed with the committee's secretariat at the
   time of submission.

### 5.1 Minimal-risk justification (draft argument for the submission)

- No patients, no patient data, no intervention in any real clinical
  encounter. All cases are synthetic.
- Participants perform a task similar to ordinary clinical reasoning
  exercises and continuing-education case discussions.
- The foreseeable harms are discomfort at debrief and reputational harm
  if an individual's performance were identified. Both are controlled by
  design: a supportive, scripted debrief that normalises missed errors,
  and confidentiality plus employer non-use provisions that keep
  individual scores inside the study.
- On that basis the study is presented as minimal risk: the probability
  and magnitude of harm are not greater than those of ordinary
  professional education activities.

### 5.2 Alteration-of-consent justification (draft argument)

Committees commonly assess incomplete disclosure against the criteria
reflected in frameworks such as US 45 CFR 46.116 (used here as a
structure for the argument, as the research report recommends; the
committee's own criteria govern). The submission would argue, point by
point:

1. **The research involves no more than minimal risk** (§5.1).
2. **The alteration will not adversely affect participants' rights or
   welfare.** What is withheld is the number, location and kind of
   planted errors. Nothing about risks, data use, confidentiality or
   withdrawal rights is withheld, and participants are told in advance
   that deliberate errors are present (authorised deception, §2).
3. **The research could not practicably be carried out without the
   alteration.** Telling participants which answers are wrong, or how
   many, would destroy the measurement: there would be nothing left to
   detect. Partial disclosure (errors exist, details withheld) is the
   least alteration that leaves a measurable construct.
4. **Participants are debriefed afterwards with the pertinent
   information.** Every participant is shown every planted error at the
   end of the session, is told the full design, and is offered
   post-debrief withdrawal of their data (§4.3).

### 5.3 What this outline is not

- It is not evidence that EKSUTH review is or is not required. The
  principal investigator's position, recorded in the filed OSF
  registration, is that institutional ethics review is not required for
  this pilot. No ethics committee has issued a determination, and none
  is claimed.
- It is not a promise about the committee's decision, timeline or
  conditions.
- No pilot or calibration session may be described as ethics-approved
  unless and until a committee has actually approved it in writing.

## 6. For adopting sites

A site adopting DUET needs its own local ethics approval, its own
consent form adapted from the template here (with its own institution,
contacts and any payment position stated), and its own data-transfer
arrangement if anonymised data are pooled. The templates in this folder
are published so that a site's submission can start from wording that
has already been worked on, rather than a blank page. See also
`adoption/external-adoption-pack.md`.
