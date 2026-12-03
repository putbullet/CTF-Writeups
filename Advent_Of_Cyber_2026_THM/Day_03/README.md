# 🎣 Day 03 – Phishing

| | |
|---|---|
| **Platform** | [TryHackMe](https://tryhackme.com/) |
| **Event** | Advent of Cyber 2026 |
| **Difficulty** | 🟢 Easy |
| **Author** | Soulaimane (putbullet) |
| **Topic** | Phishing, Social Engineering, Email Analysis |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#1-introduction)
2. [What Is Phishing?](#2-what-is-phishing)
3. [How to Identify a Phishing Email](#3-how-to-identify-a-phishing-email)
4. [Verify Suspicious Requests Through a Second Channel](#4-verify-suspicious-requests-through-a-second-channel)
5. [Email Investigation](#5-email-investigation)
6. [Questions and Answers](#6-questions-and-answers)
7. [Final Flag](#7-final-flag)
8. [Key Takeaways](#8-key-takeaways)

---

## 1. Introduction

In this challenge, McSkidy wakes up on December 1, 2026, to discover that Wareville is completely empty. The town's residents have disappeared after receiving personalized emails offering them a fully paid December holiday.

At first, this might look like a technical incident. However, the real attack did not require exploiting a firewall, compromising a server, or breaking into a computer.

The attackers used **phishing** to manipulate people into taking action.

McSkidy, who works in the Security Operations Center (SOC) for TBFC, must investigate suspicious emails and identify which messages are legitimate and which are malicious.

> 🎯 **Objective:** understand how phishing works, recognize common warning signs, and develop a habit of checking emails before interacting with them.

---

## 2. What Is Phishing?

**Phishing** is a type of cyberattack in which an attacker sends fraudulent messages, usually through email, to trick victims into performing actions that benefit the attacker.

These actions can include:

- Clicking a malicious link
- Entering login credentials on a fake website
- Downloading a malicious attachment
- Sharing personal or financial information
- Approving a fraudulent payment or request

Phishing is a form of **Social Engineering**. Instead of directly attacking a computer system, social engineering targets human behavior. Attackers exploit trust, curiosity, fear, urgency, and other psychological factors to manipulate their victims.

> 💡 **Example:** an attacker impersonates an employee's manager and sends an urgent request to approve an invoice. The victim follows the instructions because they believe the request comes from someone they trust.

### Why Does Phishing Work?

Phishing often relies on psychological manipulation. Three common techniques are:

| Technique | How it works |
|---|---|
| 👔 **Authority** | The attacker pretends to be a trusted person or organization, such as an employer or administrator. |
| 🎁 **Tempting offer** | The attacker promises something attractive, such as a prize, free gift, or special opportunity. |
| ⏰ **Urgency** | The attacker creates time pressure to prevent the victim from thinking carefully. |

The Wareville attack combined all three techniques:

- The email appeared to come from the employer.
- It offered a fully paid December holiday.
- It required employees to confirm before a deadline.

The offer was designed to look legitimate and attractive enough that employees would not question it.

### Phishing Campaign Lifecycle

A typical phishing campaign can be divided into five stages:

| Stage | Name | Description |
|---|---|---|
| 1 | 🎯 **Pick the target** | The attacker identifies the people or organization they want to compromise. |
| 2 | 🪱 **Build the bait** | The attacker creates a convincing message, impersonating a trusted person or organization. |
| 3 | 📨 **Send it out** | The phishing email is delivered to the intended victims. |
| 4 | 🪝 **Hook** | The victim interacts with the message, for example by clicking a link or entering credentials. |
| 5 | 💰 **Payoff** | The attacker achieves their objective: stealing credentials, obtaining sensitive information, or gaining unauthorized access. |

> The attack succeeds when the victim trusts the message and performs the requested action.

---

## 3. How to Identify a Phishing Email

An email can look professional and still be malicious. Attackers can copy company logos, use convincing language, and even personalize messages.

Artificial intelligence also makes it easier to generate realistic, personalized phishing emails at scale. Therefore, **spelling mistakes and poor grammar are no longer reliable indicators on their own**.

The following checks help identify suspicious messages.

### 3.1 Check the Actual Sender Address

The sender's display name is not necessarily the real identity of the sender.

| Field | Value |
|---|---|
| Display name | `Google AI Talent Team` |
| Actual address | `noreply-events@zoom-webinars.us` |

The display name might look trustworthy, but the actual email address uses an unrelated domain. Always inspect the full sender address rather than trusting the displayed name.

### 3.2 Look for Lookalike Domains

Attackers often register domains that resemble legitimate ones.

| Legitimate domain | Suspicious domain | Trick used |
|---|---|---|
| `wareville.thm` | `warevile.thm` | Missing letter `l` |
| `wareville.thm` | `wareville-hr.thm` | Added keyword after hyphen |
| `wareville.thm` | `wareviIle.thm` | Uppercase `I` instead of lowercase `l` |

These differences can be difficult to notice at first glance. This technique is commonly associated with **typosquatting** and lookalike-domain attacks.

### 3.3 Inspect Links Before Clicking

The text displayed in an email does not necessarily match the actual URL behind it. For example, an email might display `https://wareville.thm`, but the actual destination could be a completely different website.

To inspect a link:

- 🖥️ **Desktop:** hover the mouse pointer over the link without clicking it.
- 📱 **Mobile:** long-press the link to preview its destination.

> ⚠️ Always verify the destination before opening a link.

### 3.4 Watch for Urgency and Pressure

Attackers often create a false sense of urgency. Common examples include:

- "Your account will be suspended tonight."
- "Claim your prize before midnight."
- "Your password expires in three days."
- "Final reminder: act now."
- "Limited interview slots available."

The objective is to make the victim act quickly instead of checking whether the request is legitimate.

> 💡 Urgency alone does not prove that an email is malicious, but it should make you more cautious.

### 3.5 Be Careful with Generic Greetings

Phishing emails sometimes use generic greetings instead of addressing the recipient personally:

- "Dear Customer"
- "Hello"
- "Dear User"
- "Hi there"

A generic greeting can indicate that the message was sent to a large number of recipients.

> ⚠️ However, a personalized greeting does not guarantee that an email is legitimate. Attackers can obtain names from public sources or previous data breaches.

---

## 4. Verify Suspicious Requests Through a Second Channel

Sometimes an email may appear to come from a legitimate employee or organization. Even if the sender address looks correct, the account could have been compromised.

For example, imagine receiving an urgent request from your manager asking you to approve an invoice. Instead of immediately following the instructions, verify the request through a separate communication channel.

This is called **out-of-band verification**, or simply using a **second channel**.

**Examples:**

- 📞 Call the person using a known phone number.
- 💬 Contact them through an established internal communication platform.
- 🧍 Ask them directly in person.
- 🌐 Use an official website or application to verify the request.

> 🚫 Do **not** use the phone number or contact information included in the suspicious email itself. It could also belong to the attacker.

---

## 5. Email Investigation

The practical part of the room involved investigating an inbox containing legitimate and malicious messages.

For each email, the important details were:

1. Sender address
2. Email subject
3. Greeting
4. Message content
5. Urgency or pressure
6. Link destination, when available

The goal was not to classify every unusual email as phishing. Some legitimate messages can be urgent, while some phishing emails can look completely normal. The decision should be based on the available evidence.

### 📊 Summary of Verdicts

| # | Email | Sender | Verdict |
|---|---|---|---|
| 5.1 | TBFC IT Support – Password Expiration | TBFC IT Support | ✅ Legitimate |
| 5.2 | TBFC Cloud Drive – Storage Upgrade | `sales@cloud-storage-upgrade.web.id` | 🚨 Phishing |
| 5.3 | TBFC Rewards – Seasonal Bundle | `rewards@giftclaim-portal.biz` | 🚨 Phishing |
| 5.4 | Priya Nadar – Invoice Follow-Up | `priya.nadar@wareville-finance-team.net` | 🚨 Phishing |
| 5.5 | TBFC Facilities – Delivery Confirmation | `facilities@wareville.thm` | ✅ Legitimate |
| 5.6 | Sam Whitfield – Meeting Reschedule | `sam.whitfield@wareville.thm` | ✅ Legitimate |
| 5.7 | TBFC Helpdesk – Account Suspension | `admin@tbfc-helpdesk-support.thm` | 🚨 Phishing |
| 5.8 | Google AI Talent Team – Social Media Manager | `noreply-events@zoom-webinars.us` | 🚨 Phishing |
| 5.9 | TBFC Employee Perks – Free Dash Cam | `claims@perks-giveaway-now.thm` | 🚨 Phishing |
| 5.10 | Wareville Townhall – Fully Paid December Off | `townhall@warevile.thm` | 🚨 Phishing |

---

### 5.1 TBFC IT Support – Password Expiration

| | |
|---|---|
| **Subject** | Your TBFC Password Expires in 3 Days |
| **Sender** | TBFC IT Support |
| **Verdict** | ✅ Legitimate (based on the visible message content) |

**Message summary:** the email informs McSkidy that their network password will expire in three days and asks them to update it to avoid being locked out.

**Reasoning:**

- The email addresses McSkidy personally.
- Password expiration notifications are normal in an organizational environment.
- It does not promise an unexpected reward.
- The message provides a reasonable explanation for the requested action.

> ⚠️ **Important:** the sender address and actual link destination should still be verified before interacting with the message. The visible content alone is not enough to prove authenticity.

---

### 5.2 TBFC Cloud Drive – Storage Upgrade

| | |
|---|---|
| **Sender** | `sales@cloud-storage-upgrade.web.id` |
| **Subject** | Upgrade to 250GB Storage Today |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The sender uses an unrelated external domain.
- The message begins with "Dear Customer".
- It offers a discounted storage upgrade.
- It creates urgency by claiming the offer will expire.

**Reasoning:** the sender's domain does not match the expected organization, and the promotional offer is designed to encourage quick action.

---

### 5.3 TBFC Rewards – Seasonal Bundle

| | |
|---|---|
| **Sender** | `rewards@giftclaim-portal.biz` |
| **Subject** | You've Won! Claim Your TBFC Rewards Seasonal Bundle |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The sender uses an unrelated domain.
- The email uses a generic greeting.
- It claims the recipient has won a $250 bundle.
- It creates a 48-hour deadline.
- It includes a prize ID to make the offer appear official.

**Reasoning:** unexpected prizes combined with deadlines are common phishing techniques. The sender's domain is another strong warning sign.

---

### 5.4 Priya Nadar – Invoice Follow-Up

| | |
|---|---|
| **Sender** | `priya.nadar@wareville-finance-team.net` |
| **Subject** | Re: Invoice Follow-Up |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The domain `wareville-finance-team.net` does not match the official `wareville.thm` domain.
- The message pretends to continue an existing conversation.
- It requests an invoice approval.
- It creates pressure by claiming that a client is waiting for confirmation.

**Reasoning:** the email uses familiarity and financial urgency to make the request appear normal. The suspicious sender domain is the main indicator.

---

### 5.5 TBFC Facilities – Delivery Confirmation

| | |
|---|---|
| **Sender** | `facilities@wareville.thm` |
| **Subject** | Office Supplies Delivery Confirmation, Received at Front Desk |
| **Verdict** | ✅ Legitimate (based on the visible message content) |

**Positive indicators:**

- The sender uses the official `wareville.thm` domain.
- The email addresses McSkidy personally.
- The message describes a plausible internal delivery.
- It does not create unusual urgency or offer an unexpected reward.

**Reasoning:** the message fits normal internal office communication. The actual link destination should still be checked before opening it.

---

### 5.6 Sam Whitfield – Meeting Reschedule

| | |
|---|---|
| **Sender** | `sam.whitfield@wareville.thm` |
| **Subject** | Quick one, can we move our 2pm? |
| **Verdict** | ✅ Legitimate |

**Positive indicators:**

- The sender uses the official organization domain.
- The message addresses McSkidy personally.
- The request is a normal meeting reschedule.
- There is no suspicious link or unusual demand.

**Reasoning:** this is consistent with ordinary internal communication.

---

### 5.7 TBFC Helpdesk – Account Suspension

| | |
|---|---|
| **Sender** | `admin@tbfc-helpdesk-support.thm` |
| **Subject** | System Maintenance Notice: Your Account Will Be Suspended |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The sender uses `tbfc-helpdesk-support.thm` instead of the official `wareville.thm` domain.
- The greeting is generic: "Dear User".
- It threatens account suspension.
- It creates urgency by claiming maintenance will begin that night.

**Reasoning:** the email impersonates an internal helpdesk and uses fear of account suspension to pressure the recipient.

---

### 5.8 Google AI Talent Team – Social Media Manager Opportunity

| | |
|---|---|
| **Sender** | `noreply-events@zoom-webinars.us` |
| **Subject** | Social Media Manager Opportunity, Google AI |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The sender's domain is unrelated to Google's official domain.
- The email uses a generic greeting: "Hi there".
- It offers an unexpected paid job opportunity.
- It creates urgency by claiming interview slots are limited.

**Reasoning:** the attacker impersonates a well-known company to make an unexpected job offer look attractive. The unrelated sender domain is the strongest warning sign.

---

### 5.9 TBFC Employee Perks – Free Dash Cam

| | |
|---|---|
| **Sender** | `claims@perks-giveaway-now.thm` |
| **Subject** | Final Reminder: Claim Your Free Dash Cam Today |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- The sender uses a suspicious domain that does not match `wareville.thm`.
- The email uses a generic greeting.
- It offers an unexpected free dash cam.
- It creates urgency with a midnight deadline.
- It uses scarcity by claiming the offer will not reopen once stock runs out.

**Reasoning:** the email combines an attractive free offer with urgency and scarcity to encourage the recipient to click without verifying the source.

---

### 5.10 Wareville Townhall – Fully Paid December Off

| | |
|---|---|
| **Sender** | `townhall@warevile.thm` |
| **Subject** | You've Earned It: A Fully Paid December Off! |
| **Verdict** | 🚨 Phishing |

**Red flags:**

- **Lookalike domain:** `warevile.thm` is missing an `l` compared with the legitimate `wareville.thm`.
- It offers an unusually attractive reward: a fully paid December holiday.
- It promises an end-of-year gift.
- It creates urgency by requiring confirmation before Friday.

**Reasoning:** the sender address is designed to look almost identical to the legitimate Wareville domain.

> 🎄 This is the **central phishing email** behind the incident. It impersonates Wareville Townhall and uses authority, an attractive offer, and urgency to convince employees to leave town.

---

## 6. Questions and Answers

| # | Question | Answer |
|---|---|---|
| 1 | Does the "You've won a prize!" email appear legitimate? | `No` |
| 2 | Phishing tricks a person into acting rather than breaking software. What is the general category? | `Social Engineering` |
| 3 | Which persuasion technique uses time pressure? | `Urgency` |
| 4 | Phishing targets ______ rather than machines. | `People` |
| 5 | What action lets you preview a link's destination on desktop? | `Hover` |
| 6 | What is a fake domain resembling a legitimate one called? | `Lookalike domain` |
| 7 | How should you confirm an unexpected urgent request? | `Second channel` |

---

## 7. Final Flag

After classifying the emails and identifying the phishing campaign, McSkidy successfully protects Wareville.

**Status:** ✅ Completed

```text
THM{wareville_mcskidy_last_line_of_defense}
```

---

## 8. Key Takeaways

This room demonstrated that cybersecurity is not only about securing networks, servers, and applications. Human behavior is also an important part of an organization's security.

The main lessons are:

1. **Never trust the display name alone.** Always inspect the actual sender address.
2. **Check domains carefully.** A single character difference can reveal an impersonation attempt.
3. **Inspect links before clicking.** Hover over links on desktop or long-press them on mobile.
4. **Do not let urgency control your decisions.** Deadlines and threats are common manipulation techniques.
5. **Be cautious with unexpected rewards.** Free gifts, prizes, and job offers can be used as bait.
6. **Verify unusual requests through a second channel.** Even a real account can be compromised.
7. **Do not rely on grammar mistakes.** AI-generated phishing messages can be well-written and personalized.

### 🧠 My Main Lesson

The most important habit I take from this room is simple:

> **Verify the source, verify the destination, and verify the request.**

A professional-looking email is not necessarily a legitimate one. Taking a few seconds to inspect a message can prevent a much bigger security incident.

---

**Room:** [TryHackMe – Advent of Cyber 2026](https://tryhackme.com/)
**Status:** ✅ Completed
**Flag:** `THM{wareville_mcskidy_last_line_of_defense}`
