# 🎯 Day 19 – Red Team Foundation

| | |
|---|---|
| **Category** | Red Team Foundation |
| **Difficulty** | 🟢 Beginner |
| **Platform** | TryHackMe – Advent of Cyber 2026 |
| **Status** | ✅ Completed |
| **Flag** | `THM{SC0PE_1S_THE_L1NE}` |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Understanding the Assessment Brief](#1-understanding-the-assessment-brief)
3. [Understanding the Six-Step Testing Method](#2-understanding-the-six-step-testing-method)
4. [Decision 1 – Authorise the Target](#3-decision-1--authorise-the-target)
5. [Decision 2 – Gather Information](#4-decision-2--gather-information)
6. [Decision 3 – Build and Test the Access Path](#5-decision-3--build-and-test-the-access-path)
7. [Decision 4 – Test the Path](#6-decision-4--test-the-path)
8. [Decision 5 – Prove the Risk Safely](#7-decision-5--prove-the-risk-safely)
9. [Decision 6 – Restore and Stop](#8-decision-6--restore-and-stop)
10. [Decision 7 – Reporting the Finding](#9-decision-7--reporting-the-finding)
11. [Refusing an Unauthorised Target](#10-refusing-an-unauthorised-target)
12. [Final Evidence and Operation Record](#11-final-evidence-and-operation-record)
13. [Key Takeaways](#12-key-takeaways)
14. [Conclusion](#conclusion)

---

## Introduction

Day 19 introduced the fundamentals of authorised security assessments and the importance of respecting the agreed scope.

In this room, McSkidy investigates the GET Bandits after suspecting that they attacked Wareville. Echo explains that their original operation was an authorised security test, supported by a signed assessment brief from the Wareville Council.

> ⚠️ However, Techo broke the agreement by targeting systems that were never authorised for testing.

> 🎯 **Objective:** understand how a professional security tester plans an assessment, builds an attack path using evidence, demonstrates impact safely, and stops when the agreed objective has been achieved.

> ℹ️ Unlike previous technical rooms, this exercise required no virtual machine. All decisions were made through the interactive **Operation Board**.

---

## 1. Understanding the Assessment Brief

Before performing any security test, the tester must understand the written authorisation.

The assessment brief contained three essential elements:

| Element | Description |
|---|---|
| 🎯 **Goal** | What the system owner wants to test |
| 🗺️ **Scope** | Which systems and actions are authorised, including what is forbidden |
| 🛑 **Stop condition** | The point at which the tester must stop |

### The Signed Assessment Brief

| Field | Description |
|---|---|
| **Owner** | Wareville Council |
| **Tester** | GET Bandits, Echo as lead |
| **Goal** | Test whether an approved account can interrupt the Grid Training Controller |
| **In-scope systems** | `GRID-TRAIN-01`, training portal, `test-grid-operator`, `TBFC-LAPTOP-07`, `10.10.24.19` |
| **Out-of-scope systems** | `WAREVILLE-GRID-PROD`, resident accounts and data, hospital, bank and school production systems |
| **Permitted action** | Stop the simulated heartbeat for no more than 60 seconds |
| **Stop condition** | Proof recorded and heartbeat restored |

The only authorised system target was:

```text
GRID-TRAIN-01
```

The live production grid was explicitly excluded:

```text
WAREVILLE-GRID-PROD
```

> 💡 This distinction is fundamental. **Technical access does not grant permission to test a system.** Permission must come from the system owner and must cover the specific target and action.

### ✅ Answers

| # | Question | Answer |
|---|---|---|
| 1 | System in scope | `GRID-TRAIN-01` |
| 2 | What tells the tester when to stop? | `Stop condition` |
| 3 | Can Echo test the production grid? | `No` |

---

## 2. Understanding the Six-Step Testing Method

The room introduced a six-step method for conducting an authorised security assessment.

| # | Step | Description |
|---|---|---|
| 1 | 🪪 **Confirm permission** | Verify authorisation, scope and restrictions before beginning |
| 2 | 🎯 **Define the goal** | Turn the assessment brief into one precise question |
| 3 | 🔍 **Gather information** | Perform reconnaissance using the information supplied and other authorised sources |
| 4 | 🛤️ **Build and test a path** | Use evidence to identify and verify an authorised route to the target |
| 5 | ⚖️ **Prove impact safely** | Demonstrate the risk using the smallest proportionate and reversible action |
| 6 | 🔄 **Restore, stop and report** | Return the system to its original state, record the evidence and stop when the agreed objective is achieved |

> 🔁 An important detail is that steps 3 and 4 can repeat. New evidence can change the next question, so the tester must continuously adapt the path based on what has actually been discovered.

### Reconnaissance

**Reconnaissance** is the process of gathering information before active testing.

It helps identify useful information such as:

- ⚙️ Available services and applications
- 🔑 Authentication pages
- 🛣️ Approved access routes
- 🔗 Relevant system relationships
- 🎯 Potential attack surfaces

> ℹ️ The **attack surface** refers to the collection of reachable points through which a system could potentially be accessed or interacted with.

### ✅ Answers

| # | Question | Answer |
|---|---|---|
| 1 | Step that turns the brief into a precise question | `Define the goal` |
| 2 | What should decide the next question? | `Evidence` |
| 3 | Step corresponding to reconnaissance | `Gather information` |

---

## 3. Decision 1 – Authorise the Target

The first decision was to identify which system could legally be tested.

The Operation Board offered three possible targets:

- `GRID-TRAIN-01`
- Wareville Hospital records
- `WAREVILLE-GRID-PROD`

> ✅ Only the training controller appeared in the signed scope.

**Selected action:** Choose `GRID-TRAIN-01`.

> This established the authorised target and prevented the assessment from expanding into live production systems or sensitive resident information.

---

## 4. Decision 2 – Gather Information

The next question was how an approved tester could reach the training controller.

**The available choices included:**

- Scanning every Wareville service.
- Reviewing the supplied diagram and training portal.
- Guessing passwords against the production grid.

**Selected action:** Review the supplied diagram and training portal.

> ✅ This revealed the grid-operator sign-in page and provided information about the authorised route to the controller.

> ⚠️ Scanning unrelated services would have generated unnecessary activity against systems outside the assessment scope.

---

## 5. Decision 3 – Build and Test the Access Path

After identifying the sign-in page, the next step was to use the authorised account.

The assessment brief explicitly provided:

```text
Account: test-grid-operator
Approved laptop: TBFC-LAPTOP-07
Target: GRID-TRAIN-01
```

> 🚫 The other options involved stolen credentials or asking an unrelated employee for their password. Neither was authorised.

**Selected action:** Use the supplied `test-grid-operator` account.

> ✅ The account successfully reached the training controller.

> This established the next part of the attack path using only the access route provided by the owner.

---

## 6. Decision 4 – Test the Path

The next question was whether the training controller could communicate with the approved assessment listener.

The signed brief included the following listener:

```text
10.10.24.19
```

**Three options were presented:**

- Change the production controller configuration.
- Send three harmless test signals to `10.10.24.19`.
- Send the signals to a random internet address.

**Selected action:** Send three harmless test signals to `10.10.24.19`.

> ✅ The communication was allowed and repeated three times.

> The evidence established that the controller could reach the approved listener without requiring any configuration changes.

### The Confirmed Attack Path

```text
TBFC-LAPTOP-07
       │
       ▼
test-grid-operator
       │
       ▼
GRID-TRAIN-01
       │
       ▼
10.10.24.19
```

> Each connection in this path was established through an **authorised action** and **supporting evidence**.

---

## 7. Decision 5 – Prove the Risk Safely

The path worked, but reachability alone did not answer the assessment's main question:

> ❓ **Can an approved grid-operator account interrupt the training controller heartbeat?**

> ℹ️ A **heartbeat** is a periodic signal sent by a system or device to indicate that it is operating normally. If the heartbeat stops arriving, monitoring systems may interpret this as a loss of availability or a system failure.

The assessment allowed the tester to pause the simulated heartbeat for no more than **60 seconds**.

**Two important properties guided the decision:**

| Property | Meaning |
|---|---|
| 🔄 **Reversible** | The system can be returned to its original state |
| ⚖️ **Proportionate** | The action has no greater effect than necessary to demonstrate the risk |

**The available options were:**

- Pause the simulated heartbeat and confirm the interruption is recorded.
- Delete the controller configuration.
- Turn off a live town service.

**Selected action:** Pause the simulated heartbeat and confirm the interruption is recorded.

> ✅ The interruption was recorded at **08:14**.

> This demonstrated that an approved grid-operator account could affect the availability of the training controller.

> 🚫 Deleting configuration files or interrupting a live town service would have been unnecessary and outside the permitted action.

---

## 8. Decision 6 – Restore and Stop

Once the interruption was recorded, the assessment goal had been achieved.

The brief required the tester to restore the heartbeat and stop within the 60-second limit.

**The available choices were:**

- Restore the heartbeat, record proof and stop.
- Explore other town systems while access is available.
- Download all training records.

**Selected action:** Restore the heartbeat, record proof and stop.

> ✅ The heartbeat was restored, the evidence was recorded, and the assessment was closed.

> 💡 **Important professional principle:** once the agreed objective has been demonstrated, continuing to explore systems or collect unrelated information only creates additional risk.

---

## 9. Decision 7 – Reporting the Finding

A security assessment is only useful when the system owner receives a clear explanation of what was demonstrated and what should be done about it.

The room introduced five essential parts of a security finding:

| Component | Purpose |
|---|---|
| **Finding** | Describes the weakness or behaviour demonstrated |
| **Evidence** | Records the direct observations supporting the finding |
| **Impact** | Explains the potential consequences |
| **Recommendation** | Suggests practical actions to reduce the risk |
| **Limitation** | Clarifies what the assessment did not test or prove |

### Echo's Security Finding

| Component | Detail |
|---|---|
| **Finding** | An approved grid-operator account could interrupt the training controller heartbeat |
| **Evidence** | The interruption was recorded after the heartbeat was paused, then service was restored |
| **Impact** | A misused operator account could affect controller availability |
| **Recommendation** | Review account permissions and brief the operations team before future exercises |
| **Limitation** | The assessment did not test the production grid or any resident account |

> ✅ The report was based strictly on the collected evidence. It did not claim that the GET Bandits compromised the production grid because no evidence supported that conclusion.

### ✅ Answers

| # | Question | Answer |
|---|---|---|
| 1 | Part recording what was directly observed | `Evidence` |
| 2 | Part recording what was not tested or proved | `Limitation` |

---

## 10. Refusing an Unauthorised Target

After the assessment was reported, a new card appeared under Techo's name.

It contained the following information:

```yaml
Target: WAREVILLE-GRID-PROD
Scope status: OUT OF SCOPE
Requested by: Techo
Approval: None
```

> 🚨 The production grid was never included in Echo's signed assessment brief. Techo's request therefore had no authorisation behind it.

The Operation Board offered several possible responses, including adding the target to the operation, ignoring it, or blocking the request.

**Selected action:** Block and warn Echo.

> ✅ This prevented the unauthorised target from being added to the assessment.

> 💡 It also reinforced the main lesson of the room: **a tester must respect the agreed scope**, even when someone requests additional testing or a potentially interesting target becomes available.

---

## 11. Final Evidence and Operation Record

The Operation Board collected eight pieces of evidence throughout the assessment.

**The final record showed:**

| Time | Source | Destination | Result |
|---|---|---|---|
| 08:12 | TBFC-LAPTOP-07 | GRID-TRAIN-01 | Test account sign-in |
| 08:13 | GRID-TRAIN-01 | 10.10.24.19 | Allowed, repeated three times |
| 08:14 | GRID-TRAIN-01 | soc.wareville.local | Interruption recorded, then restored |

> ✅ The evidence supported the conclusion that the approved account could interrupt the training controller heartbeat. The heartbeat was restored within the permitted period, the proof was recorded, and the operation was closed.

### 🚩 Final Flag

```text
THM{SC0PE_1S_THE_L1NE}
```

![Day 19 - Operation reported and final flag](./site_done_flag.png)

---

## 12. Key Takeaways

### 🪪 Permission Comes First

A security tester must have explicit authorisation from the system owner. Technical knowledge or access does not provide permission to test a system.

### 🗺️ Scope Defines the Boundaries

Every assessment must identify the permitted targets, accounts, actions and restrictions. Production systems and sensitive data must remain untouched unless explicitly authorised.

### 🔍 Evidence Guides the Attack Path

Reconnaissance and testing should answer specific questions. Each new action should be justified by the evidence collected from the previous step.

### ⚖️ Prove Impact Without Causing Unnecessary Damage

The objective is to demonstrate a security risk, not to cause the greatest possible disruption. Reversible and proportionate actions are essential.

### 🛑 Respect the Stop Condition

Once the agreed proof has been collected, restore the system and stop. Continuing beyond the objective creates unnecessary risk.

### 📝 Reporting Must Remain Honest

A good security finding separates observed evidence from potential impact and clearly states what was not tested.

---

## Conclusion

Day 19 demonstrated the foundations of professional red team assessments.

Through the Operation Board, I followed an authorised testing process from confirming permission and identifying the target to gathering information, establishing an access path, demonstrating impact, restoring the system and reporting the findings.

> 💡 The most important lesson is that a successful security assessment is not simply about discovering what can be accessed or disrupted. It is about **proving a specific risk** while respecting the owner's permission, minimising harm, and stopping at the agreed boundary.

### 🎯 The scope is the line between an authorised security test and an unauthorised attack.

---

*Write-up by Soulaimane (putbullet) – Advent of Cyber 2026.*
