# Privacy & Trust

AI Meeting Delegate processes meeting information to provide the coverage,
alerts, catch-up answers, and summaries an authorized user requests.
This page explains the software's data handling and its boundaries. It is not
a certification, contract, legal notice, or guarantee about every deployment.

Your deployment operator is responsible for identifying the hosting environment,
permitted AI services, applicable policies, approval status, and effective
retention arrangements. A safeguard described here is not evidence that every
self-hosted installation has configured it correctly.

## Before delegating

Only delegate meetings you are authorized to attend and capture. Follow the
rules that apply to participant notice, consent, confidentiality, and AI use.
Confirm the host permits an assistant. An automated attendance notice does not
replace any other required permission, especially when meeting chat is unavailable.

Use non-sensitive test content and your own subscriber address for onboarding.
The example `user@example.com` is fictitious.
Configure recipients and delivery before delegation using the [Quickstart](quickstart.md).

## Information categories and purposes

Available information depends on the enabled features, Webex access, and capture sources.

| Information | Purpose and handling |
| --- | --- |
| Account identity and preferences | Associate requests with the signed-in workspace and apply the user's settings. |
| Meeting details and participant information | Identify the selected meeting, schedule attendance, show status, and provide meeting context. |
| Captions, transcript text, meeting chat, or received audio | Produce captured context, keyword matches, catch-up answers, and summaries when those sources are available. Audio may be processed for speech-to-text. |
| Shared-screen images and extracted text, when enabled | Provide visual context for relevant shared content. Capture can include personal or sensitive information shown on screen. |
| Summaries, action items, alerts, questions, and generated answers | Provide requested insights, deliver updates, and support later review of the meeting record. |
| Subscriber addresses, filters, and delivery choices | Decide which configured recipients receive a delegation's keyword alerts. |
| User feedback, screenshots, and optional diagnostics | Investigate a submitted issue. Free text and images can contain information beyond the intended diagnostic details. |
| Usage and operational records | Support adoption measurement, reliability, troubleshooting, and service health. These records are not necessarily anonymous. |
| Webex and configured AI-provider credentials | Authorize the application's access to connected services. Protect these separately from ordinary meeting content. |

A missing transcript source or unavailable screen capture does not mean a complete
record exists elsewhere. An AI-generated answer is not proof that a particular
statement, participant, or screen was captured accurately.

## Processing lifecycle

1. **Configure and authorize.** The user signs in, selects a meeting, and chooses
   the persona, capture options, subscribers, and delivery settings.
2. **Join and capture.** A meeting worker joins subject to meeting permissions and
   host admission. Available captions, received audio, chat, or enabled shared
   content can supply meeting context.
3. **Analyze.** Keyword matching and configured AI services process relevant
   context to produce alerts, suggested responses, catch-up answers, or summaries.
   Requests can include meeting text, visual context, and persona instructions.
4. **Store and review.** The deployment can retain meeting evidence and generated
   results for live views, history, and summary regeneration.
5. **Deliver.** Enabled Webex messages create copies for configured recipients
   outside the application's own meeting record.
6. **Stop or remove.** Leaving ends participation; deleting an app record and
   requesting deletion from other systems are separate actions.

Not every feature uses every source. A successful join is not proof that capture,
AI processing, or message delivery succeeded. Review the reported result.

## Hosting and provider boundaries

Application hosting is deployment-specific. Hosting the application on premises,
on a private network, or on a laptop does not establish where Webex, AI processing,
speech-to-text, backups, or messaging services operate.

The configured AI service may receive transcript excerpts, shared-content context,
questions, and instructions needed for a requested result. Default and fallback
providers can have different processing locations, subprocessors, retention
settings, and data-use terms. Check both, not just the preferred model.

Do not assume a custom provider, a consumer chatbot account, or another model from
the same vendor has the same approval scope or protections as an approved service.
Use only providers permitted for the meeting's information and intended purpose.

This application does not establish a universal no-training promise, a particular
processing region, or guaranteed removal of personal information from every AI
request. Names, customer information, and other personal data may remain in
captured context. Confirm the actual provider arrangement with the operator.

## Capture is not the same as recording

The assistant can use available Webex captions or process received audio for
speech-to-text. Enabled shared-screen capture is a separate source.

**Turning off Webex recording or transcription is not a universal stop-capture control
for the assistant.** It may still receive another permitted source, including audio.
Use **Leave**, or ask the host to remove the assistant, and verify participation
has ended when you want it to stop attending.

Processing received audio is not a promise that a complete audio or video recording
is saved. It also does not establish that no temporary audio exists. Ask the operator
which audio buffers, temporary files, recording features, and retention settings
apply to the deployment. A Webex recording is a separate artifact with its own controls.

## Access, recipients, and sharing

Normal application access is scoped to the signed-in owner's workspace.
A subscriber is a notification recipient, not a grant of access to the owner's
workspace. Authorized service operators and configured services may still need
access to process or administer the deployment.

The integration API uses separately scoped credentials and exposes derived
summaries and insights rather than raw transcript access through that API.
This does not mean raw transcripts are absent from the application or its storage.

Review the delegation's saved subscriber selection, email addresses, filters,
delivery modes, and severity threshold. Keyword DMs can contain a meeting title,
matched keyword, speaker, and transcript excerpt. These messages can themselves
be sensitive. A subscriber threshold controls alert routing; it is not a
data-classification or redaction policy.

Meeting-end summaries and morning digests use separate preferences and the owner's
configured summary/digest email. They are not automatically sent to everyone
selected for keyword alerts. See [delivery controls](user-guide.md#delivery-controls-are-separate).

In-app nudges are separate again. The live-nudges preference currently saves its
value but is not enforced by the nudge path; do not rely on it as an opt-out.
See the [known limitation](user-guide.md#nudge-toggle-limitation).
Notification preferences do not stop meeting capture.

Messages, downloads, screenshots, forwarded summaries, and other exported copies
have their own access and retention boundaries. Removing the app record cannot
recall copies already delivered or made by another person.

## Protection of stored information

Webex OAuth and user AI-provider tokens are encrypted before application storage
using operator-managed secrets. Authorized application services must still be
able to use these credentials to perform the requested operations.

**Infrastructure encryption** for databases, volumes, worker storage, logs, and
backups is a separate deployment responsibility. This public guide does not assert
that every installation has those protections enabled or that every transcript
field has separate application-level encryption. Authorized application or
database access may return readable meeting information.

Use the deployment's approved HTTPS entry point and verify the security of
connections to supporting services. Encrypted transport and encrypted storage
are not cryptographic end-to-end encryption in which only meeting participants
can decrypt the content: authorized application and AI services process it.

Storage controls do not automatically extend to exported files, delivered
messages, provider request histories, external backups, or recipient devices.
Confirm their protections, access rules, and key-management arrangements separately.

## Feedback and operational records

Feedback text, attachments, and optional diagnostics are separate from routine
meeting capture. Review everything you submit. A screenshot or free-text report
can unintentionally disclose a real meeting, customer information, or credentials,
even when additional connection diagnostics are not selected.
Screenshots and connection diagnostics are optional. Scrub sensitive information
before sending; see [Support](support.md) for the feedback flow and separate
private security route.

Operational and adoption records may be associated with a user, workspace,
delegation, or event time; they are not necessarily anonymous merely because
their purpose is service health. Ask the operator which identifiers and events
are collected, who can inspect them, and how long they are retained.

This documentation website does not embed analytics, remote fonts, or scripts.
That statement describes these documentation pages, not every application
service or the hosting platform's own operational records.

## Retention and deletion

Meeting evidence and generated results may remain available for history and
summary regeneration. **Do not assume a displayed retention preference proves
automatic removal of all meeting information.** This guide does not assert a
universal, verified deletion deadline.

Ask the operator for the effective policy for each copy:

- Active application records and associated captured context.
- Worker buffers, temporary storage, logs, and operational/adoption records.
- Backups, replicas, exports, and recipient devices.
- AI and speech-processing provider records.
- Webex recordings, transcripts, and delivered messages.

Leaving a meeting, signing out, or disconnecting an integration does not erase
previously processed information. Use the delegation's **Delete** workflow where
available to remove its app record and associated capture history. Confirm the
scope and outcome with the operator when broader deletion is required; that
action does not recall Webex DMs, exports, recipient copies, or separately
managed backups and provider records.

For access, copy, correction, or deletion concerns, use the deployment's private
support channel. Identify the record and systems involved privately, including
whether the request concerns the application, a Webex artifact, a message, a
backup, or an AI provider.

## AI limitations and assurance status

Transcription can confuse speakers, names, numbers, or context. Pattern alerts
can miss relevant discussion or trigger on irrelevant wording. AI output can
omit facts or generate an incorrect interpretation.

Review evidence before relying on decisions, action owners, deadlines, sentiment,
or a suggested response. Do not treat the assistant's output as a human attendee's
approval, commitment, or an authoritative record without review.

Technical safeguards and the use of an approved AI service do not, by themselves,
prove completed security, privacy, legal, or responsible-AI review for every
application deployment or meeting use case. Confirm the current approval scope,
permitted information, and remaining restrictions with the operator.

## Questions and private support

Ask your operator:

- Which services and models process the meeting, including fallback and speech processing?
- Where are records, captures, temporary files, and backups stored, and for how long?
- Which notice, consent, information-classification, and recipient restrictions apply?
- Who can administer the service and manage its credentials, keys, and operational records?
- How can you verify capture has stopped or request deletion across separate systems?

Never put real meeting titles or links, transcripts, participant details,
customer screenshots, credentials, or private infrastructure details in a public
support report. Use only a sanitized symptom for a public documentation question;
report access issues, security concerns, or sensitive requests privately.

Return to the [User Guide](user-guide.md) or [Quickstart](quickstart.md).
See [Release Notes](release-notes.md) for documentation updates and application release boundaries.
