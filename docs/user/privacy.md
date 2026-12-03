# Privacy & Trust

AI Meeting Delegate processes meeting information to provide captured context,
alerts, catch-up answers, and summaries. This page describes application behavior,
not a certification, contract, or guarantee about any particular deployment.
Ask your administrator about the policies and services used for your workspace.

## Before delegating

Only delegate meetings you are authorized to capture and process.
Follow your organization's rules for participant notice, consent, confidentiality,
and use of AI services. Confirm the host permits an assistant to attend.
Do not assume automated meeting notices meet every policy or legal requirement,
especially when meeting chat is unavailable.

For a first test, use non-sensitive synthetic content and your own recipient
address. `user@example.com` in these guides is fictitious, not a real recipient.
See the [Quickstart](quickstart.md) for configuration before delegation.

## Information the application handles

Depending on enabled capture and available meeting sources, information can include:

- Your Webex sign-in identity, calendar meeting details, and delegation settings.
- Meeting links, titles, schedules, participant information, and subscriber addresses.
- Captured transcript text, meeting chat, and shared-content images or extracted text.
- Generated alerts, suggested responses, catch-up answers, analysis, and summaries.
- Service credentials used for Webex access and user-configured AI providers.

Not every meeting supplies every source. Missing capture does not mean the
application has a complete record elsewhere, and an AI answer is not proof that
the original speech or shared content was captured accurately.

## Where information may go

The application backend stores workspace and meeting records. Captured context
can be sent to the configured AI service to generate analysis and summaries.
Shared-content analysis may process images or extracted text. Transcription
depends on the deployment's caption and speech-to-text configuration.
Do not assume all processing is local, within a particular country, or excluded
from a provider's retention or training practices without checking with the operator.

Webex receives data needed for sign-in, meeting participation, and enabled
messaging. Keyword alert DMs can include a meeting title, matched keyword,
speaker, and captured transcript excerpt. Summary and digest DMs contain derived
meeting information. Verify the recipient before enabling any delivery route.
Messaging creates copies outside the application's own stored meeting record.

Audio can be processed for speech-to-text when audio fallback is used.
Processing audio is distinct from keeping a stored meeting recording; do not
assume either that a complete recording exists or that no temporary audio is
handled. Ask the operator about audio processing, temporary storage, and retention
for your deployment.

## Recipient and access boundaries

The backend scopes workspace records to the signed-in owner. A subscriber record
is a notification recipient, not a grant of access to the owner's app workspace.
The integration API uses separately scoped credentials and exposes derived
summaries and insights rather than raw transcript access through that API.
This does not mean raw transcripts are absent from the app or its storage.

Live keyword subscriber DMs use the delegation's selected recipients, filters,
delivery choices, and the subscriber DM severity threshold. In-app engagement
nudges are separate. Meeting-end summaries and morning digests use separate
preferences and the owner's configured summary/digest email.
These delivery routes are not interchangeable; review each one independently.
See [delivery controls](user-guide.md#delivery-controls-are-separate).
The live-nudges preference is currently not enforced by the nudge path; it is
not a reliable opt-out. See the [known limitation](user-guide.md#nudge-toggle-limitation).
Notification preferences do not stop meeting capture. Use **Leave**, then verify
the assistant has left, when you want to stop its participation.

OAuth and user AI-provider tokens are encrypted in application storage using
operator-managed application secrets. This is not end-to-end encryption of all
meeting content and does not establish how databases, backups, logs, devices,
or external providers are secured. Hosting access and production configuration
remain operator responsibilities.

## Retention and deletion

Meeting evidence and generated results can be retained so the app can display
history and regenerate summaries. Do not assume automatic expiry or a fixed
retention period. Ask your administrator about database, shared-content storage,
worker storage, operational logs, backup retention, and deletion procedures.

Use **Leave** to stop the assistant attending a meeting. Leaving or signing out
is not a request to erase stored records. The delegation **Delete** action
removes the app's delegation record and associated capture history through the
application workflow; it cannot recall Webex DMs, exported material, screenshots,
recipient copies, or backups governed by separate policies.
Confirm any broader deletion needs with your administrator.

## AI limitations

AI output may be incomplete, misleading, or incorrect. Transcription can confuse
speakers, names, numbers, or context. Pattern alerts can miss relevant discussion
or trigger on irrelevant wording. Review source evidence before relying on
decisions, action owners, dates, sentiment, or a suggested response.
Do not treat the assistant as a human attendee's approval or as an authoritative
record without appropriate review.

## Questions for your administrator

- Which AI and transcription services process this workspace's meeting content?
- Where are app records, shared captures, and backups stored, and for how long?
- What notice, consent, and sensitive-content restrictions apply to these meetings?
- Who can administer the deployment and manage encryption secrets or integrations?
- How should you report an access issue or request deletion beyond an app record?

Never submit credentials or private meeting material in a public support report.
Use your organization's private support channel for sensitive troubleshooting.
This static documentation hub contains no remote fonts, scripts, or analytics;
that statement describes these documentation pages, not all deployed app services.

Return to the [User Guide](user-guide.md) or [Quickstart](quickstart.md).
