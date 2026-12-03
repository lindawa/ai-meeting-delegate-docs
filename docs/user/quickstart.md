# Quickstart

Set up AI Meeting Delegate before sending your first assistant to a meeting.
Start with a non-sensitive test meeting and your own subscriber address.

## 1. Open your workspace

Open the **app URL provided by your administrator** in a desktop browser.
The documentation site is not the app and cannot sign you in.
Sign in with Webex and approve the requested access if permitted by your organization.
Use **Settings > Webex** to check your recipient email for summaries and digests.
Throughout this guide, `user@example.com` is fictitious; enter your own Webex email.

Your administrator configures the Webex OAuth integration, API client credentials,
meeting workers, and AI service. End users do not register an OAuth integration
or paste application client secrets into Settings.

## 2. Set up keywords and subscribers first

Open **Settings > Alerts and keywords** before creating a delegation.

1. Under **Keywords**, choose **Add keyword**. Enter `project update` as a simple
   **Exact** pattern and set its severity to **Warning**. Add `action item` the same way.
   New keywords start at Info, so explicitly change their severity for this test.
2. Under **Subscribers**, choose **Add subscriber**. Use a recognizable name,
   your own Webex **Email** (`user@example.com` in this example), and a suitable role.
   Set **Delivery** to **App and Webex DM**.
   In **Keyword filters**, enter `project update, action item` to correspond to your patterns.
3. Choose your entry as **Default subscriber** in this same settings section.
   Select **Save alerts** and wait for **Saved** before leaving the section.

![Alerts and keywords settings: keywords, subscriber email and delivery, and Save alerts](assets/alerts-setup.png)

Screenshot callouts: **1 = keywords**, **2 = subscriber**, **3 = save**.

The default subscriber DM threshold is **Warning**. Info-only matches do not
trigger subscriber DMs at that threshold. Use Warning keywords for this test;
change the threshold deliberately later if you need lower-severity DMs.
Filters select matching keyword patterns, not arbitrary topics in a meeting title.
See [keyword matching and filters](user-guide.md#keyword-matching-and-filters).

## 3. Choose your persona default

Open **Settings > Personas**, select a **Default persona**, and **Save personas**
if you changed it. The persona shapes the assistant's analysis and responses.
**Default subscriber** is in **Alerts and keywords**, not in Personas.
These are separate defaults; check both before your first delegation.

## 4. Save delivery preferences

Open **Settings > Delivery preferences** and review these controls:

- **Working hours start**, **Working hours end**, and **Working hours timezone**:
  choose the local hours and timezone for in-app engagement nudges.
- **Subscriber DM alert threshold**: keep **Warning** for the Warning keywords above.
  Critical permits only Critical alerts; Info also permits Info alerts.
- **Real-time engagement nudges during working hours**: these are in-app suggestions,
  not subscriber keyword DMs. The toggle currently saves a preference but does
  not reliably control delivery; see the [known limitation](user-guide.md#nudge-toggle-limitation).
- **Send a Webex DM summary when a delegated meeting ends** and the morning
  digest switch: choose separately, using your **Settings > Webex** recipient.
- **Morning digest hour** and **Morning digest timezone**: set the digest schedule.
  This timezone is separate from **Working hours timezone**; review both.

Select **Save delivery preferences** and wait for **Saved**.
Changing **Default delivery** here does not replace each subscriber's Delivery.

![Delivery preferences with working hours, subscriber DM threshold, live nudges, and summary scheduling](assets/delivery-preferences.png)

Callouts: **1 = DM delivery and severity threshold**, **2 = summary and digest
preferences**, **3 = Save delivery preferences**. Nudges and summaries do not set up subscriber alerts.

## 5. Delegate a test meeting

Confirm that the host permits the assistant and that participants receive any
notice or consent required by your organization. Then open **Delegate a meeting**.

1. Select a meeting from the calendar, or choose **Add by link** and enter a Webex
   meeting link. Check its title and schedule; schedule link-based meetings if needed.
2. Continue to assistant configuration. Check the persona and media choices.
   Under **Subscriber alerts**, select the subscribers for this delegation.
   Confirm your own email, matching keyword filters, and a DM-enabled delivery option.
   Delegation options use the shorter label **App and DM** for App and Webex DM.
3. Continue to **Review**. Under **Selected subscribers**, review the recipients,
   filters, and delivery choices again before confirming the delegation.

![Delegation subscriber selection with selected recipients, matching filters, and delivery choices](assets/delegation-subscribers.png)

Callouts: **1 = selected subscriber**, **2 = matching filters**, **3 = App and DM**.
Without a selected, DM-enabled subscriber, there are no subscriber Webex DM live
keyword alerts. A default persona, live nudges, or summary delivery is not a substitute.
New delegations require a subscriber selection; use **Create subscriber** if needed.

## 6. Confirm capture and alert delivery

Open the meeting from **Delegations**. A waiting-room state may need host admission.
Check that the **Transcript** updates before testing alerts.
Say a configured test keyword during permitted capture, then check the app and
your Webex DMs. Delivery needs a matching pattern, recipient filter, DM-enabled
subscriber, and sufficient severity, as well as a working messaging connection.

Use **Catch up** for a question about captured context and **Insights** for alerts
and summaries. Missing captured context cannot be recovered by asking the AI.
Use **Leave** and confirm when you want the assistant to stop attending.

## 7. Review the outcome

After the meeting ends, review its saved summary before sharing or acting on it.
AI output can miss context or be incorrect. Verify decisions and owners yourself.
Summary Webex DMs and morning digests use their own settings and recipient;
they are not sent to everyone selected for keyword alerts.

For missing DMs, start with [troubleshooting](user-guide.md#troubleshooting).
Continue with the [User Guide](user-guide.md) or [Privacy & Trust](privacy.md).
For feedback, see [Support](support.md); see [Release Notes](release-notes.md)
for documentation updates and verified application release information.
