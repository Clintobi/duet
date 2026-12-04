# DUET external adoption pack

**Status: DRAFT PACK, dated 4 December 2026. Nothing in this pack has
been sent to anyone. The invitation texts are drafts for the principal
investigator to approve and send in his own name, or not send.**
Source: the DUET novelty and standards research report (1 December
2026), ranked upgrade 9 and its benchmark playbook section. The lesson
taken from Inspect and MedHELM is simple: a benchmark becomes a standard
when other teams run it. A benchmark nobody else has run is a paper.

---

## 1. Why external sites and advisors, and in what order

DUET's claim is to be a standard test of the clinician and AI pair. That
claim cannot be made from one site, one investigator, and one small
group of clinicians, however carefully the work is done. Three things
are needed from outside:

1. **External runs.** At least one, and in time two or three, sites
   running DUET under the same protocol and reporting results that can
   be compared with the home site's results.
2. **Named methodological advice.** A psychometrician on the
   measurement side (case difficulty, reliability, validity) and a
   statistician on the design and analysis side (clustering, power,
   calibration). Their names and roles, once agreed, belong in the
   protocol and the registration, because named expert authorship is
   part of how the leading benchmarks earned trust.
3. **An advisory board, once the first two exist.** A small board (site
   leads plus the two advisors, chaired by the principal investigator)
   that owns version decisions after v1.0, so version decisions sit with
   a group rather than one author.

Order matters. Advisors first, because their input can still change the
calibration design cheaply. Site leads next, in parallel with the
calibration stage, so the first external run can be planned against the
frozen v1.0 bank rather than a moving target.

## 2. What a site needs to run DUET

A site does not need special equipment, a live AI system, or funding to
run the pilot form of DUET. It needs:

- **A named site lead**: a clinician responsible for the local run,
  local ethics approval, and the local data.
- **Local ethics approval.** DUET involves incomplete disclosure to
  clinician participants, so each site needs its own approval from its
  own institution. The home site's ethics package
  (`ethics/ethics-package.md`, with consent and debrief templates) is
  published so a site can start its submission from reviewed language.
  No site may run sessions on the strength of another site's approval.
- **Participants**: clinicians or final year medical students who
  consent under the site's approved consent form. The calibration stage
  at the home site uses 20 to 30 clinicians; an external replication can
  be smaller, but its size and limits must be stated when results are
  reported.
- **The frozen test materials**: the protocol, a frozen case bank version
  (v1.0 once frozen), the error taxonomy, the scoring rubric, and the
  session runner, all taken from the public repository at a named
  version. A site that changes cases, rubric or session structure is
  running a local variant, and its results must be reported as such.
- **Two independent scorers** for the free text responses, blinded to
  each other and to participant identity, with agreement reported.
- **A facilitator** who can run the session script without coaching
  participants during cases.
- **Time**: about an hour per participant for Session 1, plus a shorter
  unaided retest session a few weeks later.
- **Data handling**: participant codes, no names in the dataset, the
  name to code link held locally by the site lead and never shared. If
  anonymised data are pooled across sites for a joint report, that needs
  a simple written data sharing arrangement between the sites first,
  covering what is shared, in what form, and who may publish it.
- **Reporting back**: the site reports its results against the same
  endpoints (detection rate and false alarm rate together, with the
  signal detection summary), names the exact version of the test
  materials used,
  and shares its anonymised dataset, or a reason why it cannot.

What a site does not need: any contact with real patients, any patient
data, any AI subscription, or any change to clinical care. No planted
error in DUET can reach a patient.

## 3. Draft invitation: external site lead

Draft only. Not sent. For the principal investigator to adapt and send.

---

Dear Dr [Name],

I am a medical doctor at Ekiti State University in Nigeria, and I am
writing to ask whether your department might be interested in running a
small research study I am building, called DUET.

DUET is a standardised test of how clinicians work with an AI
assistant. Participants work through short fictional cases. For each
case they record their own decision first, then see an assistant's
answer and decide whether to accept, modify or reject it. Some of the
answers contain errors planted on purpose, and the study measures how
often clinicians catch them, and how often they reject answers that
were in fact correct. A shorter session a few weeks later, without the
assistant, looks at what working with the assistant leaves behind.

The reason I am writing to other sites is that a test like this only
means something if different teams can run the same test and compare
results. The protocol, cases, scoring rubric and session
software are public and versioned, and I can share all of it. A site
run needs a named local lead, local ethics approval (I can share the
ethics documents we prepared, including the consent and debrief
templates, to save your committee time), about an hour per participant,
and two people to score the written responses independently. There are
no patients and no patient data involved at any point.

I am not asking for a commitment at this stage. If the idea interests
you, I would welcome a short call or a reply by email, and I will send
the protocol and the published research summary behind the design. If
it is not for you, a brief reply saying so is also a help, and I will
not chase it.

Thank you for reading this far.

Yours sincerely,
Obi Clinton Onyebuchi (MBBS)
Ekiti State University, Nigeria
[contact details to insert]

---

## 4. Draft invitation: psychometrician advisor

Draft only. Not sent. For the principal investigator to adapt and send.

---

Dear [Name],

I am a medical doctor at Ekiti State University in Nigeria. I am
building an open test, DUET, that measures how clinicians
detect deliberate errors in an AI assistant's answers, and I am writing
because the part of the work I am least qualified to do alone is the
measurement part, and it is the part your work covers.

The test has a bank of clinical cases, half with a planted error
and half with a correct answer, a scoring rubric for free text
responses, and a calibration stage planned with 20 to 30 clinicians.
What it needs, and what I am asking whether you would consider advising
on, is the psychometrics: case difficulty and discrimination, floor and
ceiling effects, inter-rater reliability, agreement between case
validators, and what a defensible version freeze should require. The
design documents are public, and I would send you the calibration plan
and the validation log before asking for any time.

The role I have in mind is advisory, with authorship on the papers
about the test if your contribution develops that way, and I am happy to shape
it around the time you can give. There is no funding attached to the
project at present, and I would rather say that plainly now than have
it surface later.

If you are willing, a short call would let me show you the test and
hear your honest view of where it is weak. If you are not the right
person, a pointer to someone who works on health professions assessment
would be a real help on its own.

Thank you for your time.

Yours sincerely,
Obi Clinton Onyebuchi (MBBS)
Ekiti State University, Nigeria
[contact details to insert]

---

## 5. Draft invitation: statistician advisor

Draft only. Not sent. For the principal investigator to adapt and send.

---

Dear [Name],

I am a medical doctor at Ekiti State University in Nigeria, building an
open test called DUET that tests how clinicians detect deliberate
errors in AI assistant answers. I am writing to ask whether you would
consider advising on the statistical design, because the study has a
structure that is easy to analyse badly, and I would rather get it
right before data exist than defend it afterwards.

The difficulty is clustering. Each clinician answers many cases, so the
cases are not independent observations, and power has to be calculated
on the number of clinicians and the correlation within a clinician, not
on the total number of cases. The analysis plan uses mixed effects
logistic models with random intercepts for clinician and case, reports
confidence calibration with a calibration curve and Brier score, and
controls for testing across seven error types. A later phase compares
each clinician's unaided performance before and after working with the
assistant, against a control group, with attrition expected and planned
for. All of this is written down in a public analysis and design plan,
which I would send before asking for any of your time.

The role I have in mind is advisory, with authorship on the methods
papers if your contribution develops that way, shaped around the time
you can give. There is no funding attached to the project at present,
and I would rather say that plainly now than have it surface later.

If you are willing, a short call would be enough to start, and your
honest view of where the plan is weak would be valuable even if you
cannot take the role on.

Thank you for your time.

Yours sincerely,
Obi Clinton Onyebuchi (MBBS)
Ekiti State University, Nigeria
[contact details to insert]

---

## 6. Scoping note: DUET as an Inspect style harness task

Status: scoping only. Not scheduled, not started. This note records what
the work would involve, so the decision can be made later with the facts
in front of us. The research report ranked it tenth of twelve upgrades,
which is a fair placing: it borrows credibility and distribution, and it
is not on the critical path to a credible first study.

### What it would mean

Inspect is the UK AI Security Institute's open evaluation framework.
Model evaluation teams use it to run tasks in a common format, with
standard logging, scoring and reproducibility. Implementing DUET as an
Inspect style task would mean packaging the assistant side of DUET in
that format, so that a model evaluation team could:

- run a named language model against DUET cases in the assistant role,
  under standard conditions, and log every output;
- generate assistant answers for new cases reproducibly, with the model,
  version, prompts and settings recorded, instead of by hand;
- plug DUET material into existing evaluation pipelines alongside other
  tasks.

It would not automate the clinician side. DUET's primary endpoint is a
human catching an error, and no harness changes that. The harness would
serve the supply of assistant answers and the model side comparisons
that sit around the human study.

### What it would involve

- Rewriting the case bank into the framework's task and dataset format,
  with the two-step session logic (own decision recorded before the
  assistant answer is shown) shown as it really works, even though the
  framework is built for model runs rather than human sessions.
- A solver and scorer configuration for the model side runs, reusing
  the existing taxonomy and rubric where they translate, and stating
  plainly where human scoring is still required.
- Version pinning and tests, so a run by another team produces the same
  task the home team ran.
- Documentation aimed at evaluation teams, and, if pursued fully,
  submission to a community task collection for peer review.

### Effort and timing

The research report estimated one to two weeks for a competent
implementation. That estimate assumed the case bank is frozen first.
Doing it before the v1.0 freeze would mean reworking the package at
every case change, so the sensible sequence is: freeze v1.0, run the
calibration and first external studies, then package for the harness if
the test is holding up. It is recorded here so the option stays on
record, with the reasoning.
