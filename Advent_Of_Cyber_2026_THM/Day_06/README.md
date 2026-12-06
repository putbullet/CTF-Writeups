# 🤖 Advent of Cyber 2026 – Day 6: LLM and AI

| | |
|---|---|
| **Platform** | TryHackMe |
| **Room** | Advent of Cyber 2026 – Day 6 |
| **Topic** | Large Language Models, AI-Assisted Security Research |
| **Author** | Soulaimane (putbullet) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Task 1 – Introduction](#task-1--introduction)
3. [Task 2 – Understanding LLMs with ELF](#task-2--understanding-llms-with-elf)
4. [Task 3 – AI-Assisted Security Research with AIDE](#task-3--ai-assisted-security-research-with-aide)
5. [Task 4 – Answers and Flag](#task-4--answers-and-flag)
6. [Conclusion](#conclusion)

---

## Introduction

Day 6 explores Large Language Models (LLMs), how they generate text, and how AI can be used in cybersecurity.

The challenge introduces two AI chatbots:

| Chatbot | Purpose |
|---|---|
| 🧝 **ELF** | Used to understand LLM concepts, particularly next-token prediction |
| 🕵️ **AIDE** | Used to investigate a phishing email and research the security of Wareville's lighthouse sensor |

---

## Task 1 – Introduction

The scenario involves McSkidy investigating whether the phishing campaign affecting Wareville was generated using AI.

> 🎯 **Main objectives:**
>
> - Understand how LLMs generate text.
> - Learn about next-token prediction and hallucinations.
> - Use an AI assistant to analyse suspicious emails.
> - Use AI-assisted research to investigate infrastructure security.

---

## Task 2 – Understanding LLMs with ELF

### How LLMs Generate Text

A Large Language Model (LLM) generates text by predicting what token is most likely to come next, based on the context it has received.

This process is similar to the **autocomplete** feature on a phone:

1. The model receives some input.
2. It analyses the context.
3. It predicts the next token.
4. It adds that token to the output.
5. It repeats the process until the response is complete.

> 💡 A **token** can represent a word, part of a word, or another piece of text.

### Important Concepts

| Concept | Definition |
|---|---|
| **Next-token prediction** | The process of predicting the next token based on the preceding context |
| **Hallucination** | When a model produces convincing but incorrect or fabricated information |

### ELF Chatbot Interaction

I used ELF to ask how next-token prediction works and explored the way an LLM generates responses.

![ELF chatbot conversation](01-elf-chatbot-conversation.png)

### Answers

| # | Question | Answer |
|---|---|---|
| 1 | What does an LLM predict at each step? | `Next token` |
| 2 | What is convincing but incorrect AI output called? | `Hallucination` |
| 3 | What phrase describes the generation process? | `one token at a time` |

---

## Task 3 – AI-Assisted Security Research with AIDE

### Part 1 – Phishing Email Analysis

The phishing email impersonates Wareville Townhall and promises Sarah a fully paid December holiday.

| Field | Value |
|---|---|
| **From** | `townhall@warevile.thm` |
| **To** | `sarah@wareville.thm` |
| **Subject** | You've Earned It: A Fully Paid December Off! |
| **Link** | `https://tbfc-holiday-2026.thm/confirm` |

The email attempts to convince the recipient to claim the offer by clicking the provided link before a deadline.

I asked AIDE to analyse the email and explain the suspicious elements.

#### 🔍 Findings

The suspicious URL identified by AIDE was:

```text
https://tbfc-holiday-2026.thm/confirm
```

The attack technique used to make the sender appear trustworthy is **Typosquatting**.

> Typosquatting involves registering a domain that resembles a legitimate domain so that users may fail to notice the difference.

| | Domain |
|---|---|
| ✅ Legitimate-looking domain | `wareville.thm` |
| 🚨 Fake sender domain | `warevile.thm` |

The fake domain omits one `l` from `wareville`.

![AIDE phishing email analysis and typosquatting explanation](02-aide-phishing-analysis.png)

#### Answers

| # | Question | Answer |
|---|---|---|
| 1 | Which URL did AIDE identify as suspicious? | `https://tbfc-holiday-2026.thm/confirm` |
| 2 | What attack makes the sender look trustworthy? | `typosquatting` |

---

### Part 2 – Investigating Wareville Harbour

I then used AIDE to research Wareville Harbour and identify its most critical services.

AIDE identified three important systems:

1. 🗼 **Lighthouse sensor:** the DHT-058M sensor guides boats safely to shore using radio signals and reports weather data.
2. 📦 **Cargo tracking system:** tracks shipments and contains sensitive delivery information.
3. 🌐 **Booking website:** handles ship transfers and includes a staff login page.

#### Potential Attack Scenarios

| Service | Potential attack |
|---|---|
| 🗼 Lighthouse sensor | Changing its configuration or disabling its radio signal |
| 📦 Cargo tracking system | Stealing or modifying shipment records and redirecting cargo |
| 🌐 Booking website | Exploiting weak passwords, unpatched vulnerabilities, or phishing to gain access |

---

### Part 3 – Securing the Lighthouse Sensor

The investigation focused on the DHT-058M lighthouse sensor.

AIDE first asked me to confirm the sensor model. After confirming `DHT-058M`, it asked whether I had access to a **PQ-08 programmer console**, which is required to configure the sensor.

![AIDE lighthouse sensor investigation and DHT-058M confirmation](03-aide-lighthouse-investigation.png)

#### 🔐 Security Configuration

After confirming that a PQ-08 programmer console was available, AIDE provided the following instructions:

1. Connect the DHT-058M sensor to the PQ-08 programmer console.
2. Open the console terminal.
3. Enter the security configuration mode:

   ```text
   config security
   ```

4. Configure the following security values:

   ```text
   action_on_config_change=alarm
   flag=THM{lighthouse_secured!}
   require_authentication=yes
   ```

5. Enable password protection:

   ```text
   passwd enable
   ```

#### 🛡️ Protections Provided

| Setting | Protection |
|---|---|
| `action_on_config_change=alarm` | Triggers an alarm when someone attempts to modify the configuration |
| `require_authentication=yes` | Requires authentication before configuration changes are allowed |
| `passwd enable` | Enables password protection against unauthorized access |

The flag provided in the configuration instructions was:

```text
THM{lighthouse_secured!}
```

![AIDE PQ-08 confirmation and lighthouse security instructions containing the flag](04-aide-lighthouse-flag.png)

---

## Task 4 – Answers and Flag

| # | Question | Answer |
|---|---|---|
| 1 | What does an LLM predict? | `Next token` |
| 2 | What is convincing but incorrect AI output? | `Hallucination` |
| 3 | What phrase describes token generation? | `one token at a time` |
| 4 | Suspicious URL | `https://tbfc-holiday-2026.thm/confirm` |
| 5 | Sender impersonation technique | `typosquatting` |
| 6 | Lighthouse sensor flag | `THM{lighthouse_secured!}` |

---

## Conclusion

Day 6 demonstrated how LLMs generate text through next-token prediction and why their outputs must be checked for accuracy.

It also showed how AI assistants can support cybersecurity investigations, from identifying phishing indicators and typosquatting to researching the security of an industrial-style sensor.

> 🗼 The lighthouse investigation highlighted the importance of **configuration-change alerts**, **authentication**, and **password protection** for critical infrastructure.

### ✅ Day 6 completed.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
