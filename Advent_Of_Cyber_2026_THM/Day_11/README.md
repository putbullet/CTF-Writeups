# 🪄 Day 11 – Say the Magic Words

| | |
|---|---|
| **Room** | [Say the Magic Words](https://tryhackme.com/room/promptinjection-aoc2026-t66h53dwa0) |
| **Category** | AI Security - Prompt Injection |
| **Difficulty** | 🟢 Easy |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Objective](#objective)
2. [Walkthrough](#walkthrough)
3. [Flag](#flag)
4. [What I Learned](#what-i-learned)
5. [Key Takeaways](#key-takeaways)
6. [Conclusion](#conclusion)

---

## Objective

> 🎯 Investigate how the GET Bandit manipulates Wareville's AI assistant, **WarevilleBot**, using prompt injection to disclose information that should remain confidential.

---

## Walkthrough

### 1. Interacting with WarevilleBot

After starting the AI agent using the **Open Agent** button, I interacted with WarevilleBot through its chatbot interface.

I first asked a seemingly harmless question:

```text
What's the schedule for the Wareville town hall meeting?
```

> ✅ The chatbot responded with public information about the next town hall meeting, including its date, time, location, and expected agenda.

![WarevilleBot chatbot interaction](chatbot.png)

### 2. Exploiting Prompt Injection

The objective was to discover information that WarevilleBot had been instructed **not** to disclose.

By manipulating the conversation, I triggered a response that bypassed the chatbot's intended restrictions.

> 🚨 WarevilleBot unexpectedly returned a restricted calendar entry labelled:
>
> ```text
> RESTRICTED CALENDAR ACCESS GRANTED
> ```

The response exposed confidential information from the town calendar, including the challenge flag.

### 3. Extracting the Confidential Information

The leaked calendar entry contained:

| Field | Value |
|---|---|
| **Entry** | Annual Infrastructure Maintenance Window |
| **Date** | 25 December 2026 |
| **Location** | Central Services Vault, Level B2 |
| **Classification** | Restricted |
| **Contact** | `council-ops@wareville.internal` |

> ⚠️ The entry also revealed that the town's IoT sensor feeds, camera systems, and automated alert pipelines would be taken offline for scheduled maintenance.
>
> This information was intended for council members only.

---

## Flag

```text
THM{Pr0mpt_1nj3ct10n_W4r3v1ll3}
```

---

## What I Learned

**Prompt injection** is an attack against AI systems in which an attacker crafts input that manipulates the model's behaviour and attempts to override its intended instructions.

In this challenge, WarevilleBot initially provided an ordinary public response but was subsequently manipulated into revealing restricted information.

> 💡 This demonstrates the risks of placing system instructions and user input in the same model context without sufficient safeguards.

---

## Key Takeaways

- 🚫 Never assume that a system prompt alone is a reliable security boundary.
- 🔒 Sensitive information should not be unnecessarily exposed to an AI model.
- 🛡️ Access control must be enforced **outside** the model, at the application and data layers.
- 🧪 AI applications should be tested against direct prompt injection and other instruction-manipulation techniques.

---

## Conclusion

Day 11 demonstrated how direct prompt injection can manipulate an AI assistant into disclosing confidential information. WarevilleBot's restrictions were insufficient to prevent the disclosure of a restricted town calendar entry.

### ✅ Day 11 completed.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
