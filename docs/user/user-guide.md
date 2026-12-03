# User Guide

Start with the [Quickstart](quickstart.md) before delegating a meeting.
This guide expands the settings, meeting workflow, and recovery checks.
Open the application using the URL provided by your administrator, not this site.

## Before your first delegation

Use a desktop browser for initial configuration and meeting capture.
Keep any browser window required by the app open and grant permissions only
when you understand the request. Capture availability depends on your deployment.
The guide reflows on mobile; a mobile browser is not a replacement for a
desktop capture worker or a promise of background capture support.

Sign in with Webex using the account authorized for your meetings.
The administrator supplies the deployment, OAuth integration, API client
credentials, messaging configuration, and AI service. You do not need to create
an application integration or handle client secrets to follow this guide.
If Settings reports a disconnected Webex account, reconnect before relying on
calendar discovery or messaging.

## Configure alerts before delegation

### Keyword matching and filters

Open **Settings > Alerts and keywords** and create your keywords first.
Each keyword has a pattern, match type, and severity: **Info**, **Warning**, or
**Critical**. New keywords start at Info. The initial subscriber DM threshold
is Warning, so choose Warning for an initial `project update` or `action item` test.

**Exact** performs a case-insensitive substring match against transcript text;
it does not require a whole-word match. **Regex** uses a case-insensitive regular
expression. Begin with Exact unless you can verify the expression yourself.
An invalid regular expression does not produce a match.

Subscriber **Keyword filters** are comma-, semicolon-, or newline-separated
values. They are compared case-insensitively against the matched keyword pattern,
not independently against every word of the transcript. Use the same simple
patterns in both places, such as `project update, action item`, for a predictable setup.
An empty filter list accepts all matched keywords; it does not disable alerts.
Subscriber filter entries can also contribute Warning-level exact keyword
patterns during capture. Explicitly configuring keywords first makes the
intended patterns and severities visible rather than relying on that fallback.

### Subscribers and defaults

In the same settings section, choose **Add subscriber** and enter a name,
Webex email, role, keyword filters, and delivery choice.
Use your own address for initial testing. `user@example.com` is fictitious.
Select **App and Webex DM** for app visibility plus subscriber DMs.
**App only** excludes subscriber DMs; **Webex DM only** permits DMs.
The app can still show captured alerts in the owner's workspace independently
of subscriber DM routing; a subscriber record does not grant workspace access.

Select **Default subscriber** in **Alerts and keywords**, then **Save alerts**.
Wait for **Saved**. The default preselects a recipient for a new delegation;
it is not permission to send every meeting to every configured subscriber.
Check the selection every time. If no default is marked, the first configured
subscriber is used as the initial choice.

![Keyword and subscriber settings with numbered setup callouts](assets/alerts-setup.png)

Callouts: **1 = keywords**, **2 = subscriber**, **3 = save**.
Changing sections with unsaved changes may prompt you to keep or discard them.
Do not assume a keyword or subscriber edit is stored until saving succeeds.

### Personas

Open **Settings > Personas** to choose and save the **Default persona**.
You can use built-in personas or add, duplicate, and edit your own personas.
Choose instructions suitable for the meeting and verify the selected persona
again in the delegation wizard. Personas guide analysis; they do not configure
subscribers or guarantee that an AI answer is correct.
The default subscriber control is in Alerts and keywords, not Personas.

## Delivery controls are separate

Open **Settings > Delivery preferences** and save changes with
**Save delivery preferences**. The controls serve different purposes:

- **Subscriber DM alert threshold** filters subscriber keyword DMs by severity.
  Warning admits Warning and Critical; Critical excludes Warning and Info;
  Info admits all three. This threshold does not hide captured app alerts.
- Each subscriber's **Delivery** controls whether keyword DMs can be sent.
  The general **Default delivery** setting is not a replacement for that field.
- **Real-time engagement nudges during working hours** is the live-nudges
  preference. In-app nudges are separate suggestions, not subscriber keyword DMs.
  The toggle is not currently enforced by the nudge path; see the limitation below.
- **Working hours timezone** interprets working-hours start and end for nudges.
  Check hours in assistant configuration too: a delegation keeps its own hours.
  Working hours are not a quiet-hours rule for subscriber keyword DMs.
- The meeting-end summary switch governs automatic summary DMs, not live alerts.
- The morning digest switch, hour, and **Morning digest timezone** govern the
  scheduled digest. Digest timezone does not set the working-hours timezone.

![Working hours, alert delivery, and scheduled summary preferences](assets/delivery-preferences.png)

Callouts: **1 = DM delivery and severity threshold**, **2 = summary and digest
preferences**, **3 = Save delivery preferences**. Review these before delegating.

Set **Your email (for digest DMs)** in **Settings > Webex** for summary and digest
delivery, and **Save webex** if changed. That address is separate from the
subscribers selected for live keyword alerts. A successful summary DM does not
prove subscriber keyword alerts are configured.

### Nudge toggle limitation

The live-nudges toggle is not currently enforced by the capture path: its value
is saved, but in-app nudges may still appear when it is off. Working hours,
captured context, AI availability, and cooldowns affect whether a nudge appears.
Do not rely on this toggle as an opt-out or privacy control. Subscriber keyword
DMs use their own recipient, delivery, filter, and severity settings.

## Optional AI provider setup

If your administrator manages AI access, use the configured providers and ask
them before changing defaults. If you are permitted to bring your own API key,
open **Settings > AI providers > Add custom provider**. Enter a provider ID,
display name, approved OpenAI-compatible **API base URL**, and **API token** if
required. Tokens require HTTPS; keep **Verify TLS certificates** enabled.
Choose **Discover models** and select a model, or enter the exact **Model** ID.
Select **Save provider**, then **Test** on the saved provider to check connectivity.
Choose different configured **Default provider** and **Fallback provider** entries
and select **Save provider defaults**. Ask your administrator if a second
configured provider is needed. Never post tokens in a support report; check
provider data-handling terms before sending meeting content.

## Select and review a meeting

Open **Delegate a meeting**. Choose calendar meetings in the displayed seven-day
window, use the range controls for another window, or use **Add by link**.
For a link-based meeting, verify the meeting link, title, and optional schedule.
Calendar discovery may take time; retry a failed lookup before assuming a meeting
does not exist. Only use a link and meeting you are authorized to delegate.

In assistant configuration, review the persona, attendance mode, and media.
Some capture modes require a desktop browser; follow the app's worker status.
If advanced working hours are shown, check them against the intended timezone.
Any extra analysis option remains separate from subscriber keyword alerts.

### Select subscribers for each delegation

Under **Subscriber alerts**, check the boxes for the intended recipients.
Confirm their email, **Keyword filters**, and **Delivery**. The wizard uses
**App and DM**, **App only**, and **DM only** as its delivery labels.
Use **Create subscriber** when the intended recipient is not configured;
review the resulting selection before continuing.

![Selected delegation subscribers with filters and delivery options](assets/delegation-subscribers.png)

Callouts: **1 = selected subscriber**, **2 = matching filters**, **3 = App and DM**.
On the separate **Review** step, check **Selected subscribers**, their filters and delivery choices,
alongside the meeting and schedule. Confirm only after the recipients are right.
New delegations require at least one subscriber. If a delegation has no effective
DM-enabled subscribers, no subscriber Webex DM live keyword alerts are sent.

The delegation stores the selected subscriber details. Editing global subscriber
settings later does not automatically rewrite an existing delegation's saved
recipients. Use the delegation's **Edit** action where available and review its
recipients again. An existing delegation's controls can differ from a new one.

## During the meeting

Open an active delegation and inspect its capture status. Joining or waiting-room
status is not proof that a transcript is arriving; the host may need to admit
the assistant. **Transcript** shows captured text when a source is available.
Available views also include **Participants**, **Meeting chat**, **Shared content**,
**Catch up**, and **Insights**. Smaller screens present these as tabs.
Chat and shared-content availability depend on the meeting and capture mode.

Use **Catch up** for a question about captured meeting context. Review **Insights**
for keyword alerts, generated analysis, and summaries. Suggestions can be wrong;
check the transcript and other evidence before using or sharing them.
Missing speech or content cannot be reconstructed reliably from a prompt.

Choose **Leave** and confirm to ask the assistant to leave and stop capture.
For a planned meeting, use **Cancel** if you no longer want it delegated.
Follow your organization's meeting-notice and consent process, including when
meeting chat is unavailable. Do not rely solely on an automated notice.

## After the meeting

Open the completed delegation from history to review its retained summary.
Review facts, decisions, action owners, and dates before forwarding the result.
When offered, **Generate & send summary** regenerates and sends a summary;
it is a delivery action, not just a local preview. Check the summary recipient
in Webex settings before using it. AI availability and retained evidence affect
generation, and retrying generation may produce different wording.

Use **Delete** only when you intend to remove a delegation record, and read the
confirmation. Deleting the app record cannot recall an already-delivered Webex
message or copies others made. See [Privacy & Trust](privacy.md) for boundaries.

## Troubleshooting

### No subscriber Webex DM keyword alerts

Check these in order; summary delivery and live nudges do not replace them.

1. Check that the transcript actually contains the test keyword.
2. In **Alerts and keywords**, confirm the pattern, match type, severity, and
   saved subscriber email. Use `project update` with Warning for a simple test.
3. Check that **Keyword filters** correspond to the keyword patterns. Empty
   filters accept all matches. Save any edits with **Save alerts**.
4. In **Delivery preferences**, verify **Subscriber DM alert threshold** permits
   the test severity, then **Save delivery preferences** if changed.
5. Inspect the delegation's own recipients. Confirm the subscriber is selected
   and its delivery permits DMs. Settings defaults alone do not update its snapshot.
6. Check Webex connection status and your recipient's address. Ask your
   administrator to investigate messaging configuration if the other checks pass.

Do not paste meeting text, tokens, private meeting links, or participant details
into a public issue. Share only a sanitized symptom and the relevant UI status.

### No in-app engagement nudge

Check the delegation's working hours and timezone. The live-nudges toggle has
the [known limitation](#nudge-toggle-limitation) described above.
Nudges depend on captured context and AI analysis and are not guaranteed for
every moment or keyword. Subscriber DM thresholds do not control these nudges.

### No summary or morning digest DM

Check **Settings > Webex** for the summary/digest recipient, then the relevant
switch in **Delivery preferences**. For digests, check the hour and **Morning
digest timezone**, not Working hours timezone. Confirm each changed section was
saved. A subscriber's email is not the summary/digest recipient setting.

### No transcript, missing meeting, or failed save

For missing meetings, verify the calendar range and connected Webex account,
then retry or use an authorized meeting link. For missing transcripts, inspect
capture status and host admission. Ask the administrator about worker or
transcription availability if it does not recover.
For failed saves, keep the section open, correct validation errors, and retry.
If settings cannot load, retry loading before editing; do not assume blank fields
represent your saved settings. Report persistent failures using [Support](support.md),
with sensitive concerns kept on the separate private route described there.

Return to the [Quickstart](quickstart.md) or read [Privacy & Trust](privacy.md).
See [Release Notes](release-notes.md) for documentation and application release boundaries.
