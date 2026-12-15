# 🕵️ Day 14 – The Pickpocket

|                    |                   |
| ------------------ | ----------------- |
| **TryHackMe Room** | [The Pickpocket](https://tryhackme.com/room/malwareawareness-aoc2026-593d0b1e31) |
| **Category**       | Malware Awareness |
| **Difficulty**     | 🟢 Easy           |
| **Estimated Time** | 30 minutes        |
| **Status**         | ✅ Completed      |

---

## 📑 Table of Contents

1. [Overview](#1-overview)
2. [Understanding Malware](#2-understanding-malware)
3. [How Do Infostealers Infect Computers?](#3-how-do-infostealers-infect-computers)
4. [Practical Lab – Simulated Infostealer](#4-practical-lab--simulated-infostealer)
5. [Room Questions and Answers](#5-room-questions-and-answers)
6. [Key Takeaways](#6-key-takeaways)

---

## 1. Overview

Day 14 focuses on information-stealing malware, commonly called **infostealers**.

These malicious programs are designed to collect sensitive information from a victim's computer, such as saved browser passwords, session data, and other personal information.

> 🎯 The room explains how infostealers work, how they reach victims, and how to reduce the risk of infection. It also provides a safe practical demonstration using a simulated infostealer.

---

## 2. Understanding Malware

**Malware** is short for *malicious software*. It refers to software designed to harm systems, steal information, or perform unwanted activities.

### Common Types

| Malware Type       | Description |
| ------------------ | ---------------------------------------------------------------------- |
| 🐴 **Trojan**      | Pretends to be legitimate software to trick users into running it. |
| 👁️ **Spyware**    | Secretly monitors users and collects information. |
| 🔑 **Infostealer** | A type of spyware specifically designed to steal sensitive information. |

**An infostealer may target:**

- 🔐 Saved browser passwords.
- 🍪 Cookies and session information.
- 🧑 Personal information.
- 📄 Other sensitive data stored on the computer.

---

## 3. How Do Infostealers Infect Computers?

Infostealers commonly spread through:

- 💿 Cracked software and pirated applications.
- 📥 Fake software downloads.
- 📢 Malicious advertisements and search results.
- 📧 Suspicious email attachments and links.

> ⚠️ Users should be careful about what they download and execute, especially when software comes from unknown sources.

### Why Are Browser-Saved Passwords at Risk?

Browsers encrypt saved passwords, but the information and the means needed to decrypt them are stored on the same computer.

> 🚨 If malware runs with the victim's user permissions, it may be able to access the browser's stored data and encryption keys. This means browser password encryption alone is not enough to protect credentials from malware already running on the machine.

### How to Protect Yourself

- 🔒 Use a dedicated password manager instead of relying only on browser-saved passwords.
- ✅ Enable Multi-Factor Authentication (MFA) on important accounts.
- 🚫 Avoid cracked software and suspicious downloads.
- 🔍 Verify download sources before executing files.
- 🔄 Keep your operating system and applications updated.

> 💡 A password manager adds another layer of protection, although malware may still capture the master password if the user enters it on an infected machine.

---

## 4. Practical Lab – Simulated Infostealer

The practical exercise takes place directly inside the TryHackMe Ubuntu VNC environment.

> ℹ️ The provided tool is a safe demonstration that simulates how an infostealer can retrieve saved browser credentials.

### Step 1 – Navigate to the Recovered Tool Directory

```bash
cd ~/recovered-tool
```

This changes the current directory to the location containing the demonstration files.

### Step 2 – List the Available Files

```bash
ls
```

This displays the files available in the directory, including:

- `peek-passwords.sh`
- `peek-passwords.py`

### Step 3 – Run the Simulated Infostealer

```bash
./peek-passwords.sh
```

> 🚨 The script displays **four saved browser logins**, including their usernames and passwords. This demonstrates how an infostealer can expose credentials stored by a browser.

**📸 Screenshot 1 – Browser credential extraction**

![Browser credential extraction](./lab_screen.png)

### Step 4 – Target the Password Manager Vault

Next, we run the tool against the password manager vault:

```bash
./peek-passwords.sh --target vault
```

> ✅ Unlike the previous command, this attempt does **not** retrieve any credentials. The password manager vault is locked and the tool cannot access its contents.

**📸 Screenshot 2 – Password manager vault access attempt**

![Password manager vault access attempt](./screen_vault_target.png)

> 💡 This demonstrates the difference between browser-saved credentials and a separately protected password manager vault.

---

## 5. Room Questions and Answers

| # | Question | Answer |
|---|---|---|
| 1 | What did the simulated infostealer retrieve from the browser? | Four saved logins |
| 2 | When pointed at the password manager vault, what did it manage to steal? | Nothing |

### 🏁 Flag

```text
THM{y0ur_br0ws3r_sp1lls_secr3ts}
```

---

## 6. Key Takeaways

- 🦠 Infostealers are malware designed to steal sensitive information.
- 🔓 Browser-saved passwords can be exposed if malware runs on the victim's computer.
- ⚠️ Browser encryption does not guarantee protection against malware with access to the user's environment.
- 🔒 A separately protected password manager vault can make credential theft more difficult.
- ✅ MFA provides an additional layer of account protection.
- 🚫 Avoiding suspicious downloads and cracked software helps prevent infection.

### ✅ Day 14 completed!

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
