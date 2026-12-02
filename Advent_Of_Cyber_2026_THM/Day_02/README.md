# 🎄 Advent of Cyber 2026 – Day 2: Password Security

| | |
|---|---|
| **Platform** | TryHackMe |
| **Room** | Password Security |
| **Difficulty** | 🟢 Easy |
| **Author** | Soulaimane (putbullet) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#1-introduction)
2. [Learning Objectives](#2-learning-objectives)
3. [Understanding Weak Passwords](#3-understanding-weak-passwords)
4. [Common Password Attacks](#4-common-password-attacks)
5. [Creating Strong Passwords](#5-creating-strong-passwords)
6. [Password Managers](#6-password-managers)
7. [Multi-Factor Authentication (MFA)](#7-multi-factor-authentication-mfa)
8. [PassSec – Practical Challenges](#8-passsec--practical-challenges)
9. [Final Answers](#9-final-answers)
10. [Key Takeaways](#10-key-takeaways)
11. [Conclusion](#11-conclusion)

---

## 1. Introduction

On Day 2 of Advent of Cyber 2026, McSkidy's SOC dashboard detects unauthorized access to **SleighTrack**, Wareville's gift-tracking system.

An attacker managed to compromise several elf accounts and modify shipment routes for three regions. The investigation revealed that the compromised accounts were protected by weak passwords:

| Elf | Password |
|---|---|
| Frosty | `snowflake123` |
| Jingle | `santa` |
| Tinsel | `wareville1` |

These passwords demonstrate common security mistakes:

- Using dictionary words
- Short passwords
- Predictable patterns
- Easily guessed combinations

> 🎯 **Objective:** understand how weak passwords are exploited and how to protect accounts using strong passwords, password managers, and Multi-Factor Authentication (MFA).

---

## 2. Learning Objectives

By completing this room, I learned how to:

- [x] Identify weak passwords and understand why they are vulnerable.
- [x] Understand common password attack techniques.
- [x] Create strong passwords using security best practices.
- [x] Understand how password managers improve password security.
- [x] Explain how MFA provides an additional layer of protection.

---

## 3. Understanding Weak Passwords

A weak password is one that an attacker can guess or discover relatively easily.

### Common characteristics

| Characteristic | Description |
|---|---|
| **Common passwords** | Words such as `password`, `admin`, or `santa` |
| **Personal information** | Names, birthdays, pet names, or other information that can be discovered |
| **Keyboard patterns** | Sequences such as `qwerty` or `tyuiop` |
| **Password reuse** | Using the same password across multiple services |
| **Short passwords** | A small number of characters makes them easier to brute-force |

### Examples of weak passwords

| Password | Problem |
|---|---|
| `123456` | Common numeric sequence |
| `password` | Dictionary word |
| `sarah1990` | Name combined with a birth year |
| `qwerty` | Keyboard pattern |
| `iloveyou` | Common phrase |
| `Fluffy99` | Pet name combined with numbers |

> 💡 **Main lesson:** a password can look complicated to a human while still being predictable to an attacker.

---

## 4. Common Password Attacks

### 4.1 Brute Force Attack

A brute-force attack attempts different password combinations until the correct one is found.

For example, an attacker might try:

```text
123456
123457
123458
123459
...
```

> ⚠️ Short and simple passwords are particularly vulnerable because there are fewer possible combinations to test.

### 4.2 Dictionary Attack

A dictionary attack uses a list of common passwords, words, and predictable combinations instead of trying every possible character combination.

An attacker might use a list containing:

```text
password
admin
welcome
santa
dragon
letmein
```

This attack is effective against passwords based on common words or phrases.

### 4.3 Credential Stuffing

Credential stuffing happens when an attacker takes username/password combinations leaked from one service and tries them on other services.

**Example scenario:**

1. A website suffers a data breach.
2. An attacker obtains a user's email and password.
3. The attacker tries the same credentials on other websites.
4. If the user reused the password, those accounts may also be compromised.

> 🔑 This is why **every account should have a unique password**.

### 4.4 Keyboard Walk Patterns

A keyboard walk is a password created by following adjacent keys on a keyboard.

Examples:

```text
qwerty
tyuiop
asdfgh
```

These passwords may look random, but they follow predictable keyboard patterns and can be included in password-cracking wordlists.

> ❓ **Question:** What is the name of the error users make when creating passwords such as `qwerty` and `tyuiop`?
>
> ✅ **Answer:** `Keyboard Walk Pattern`

---

## 5. Creating Strong Passwords

The most important characteristic of a strong password is **length**.

A longer password generally provides more possible combinations, making it harder to guess or brute-force, provided that it is not predictable.

However, length alone is not enough. A password should also be **unpredictable** and **unique**.

### Password strength progression

The room demonstrates how a password can be improved step by step.

| # | Password | Assessment |
|---|---|---|
| 1 | `dragon` | ❌ **Weak** – common dictionary word that easily appears in password lists |
| 2 | `dragoncastlefirekingdom` | ⚠️ **Longer but predictable** – combines related, predictable words |
| 3 | `marbletrumpetcactusrailway` | ✅ **Stronger passphrase** – combines unrelated words, making it less predictable |
| 4 | `m4rbl3-Trump3t-c4ctu5-r4i1W4y@#!` | 💪 **Additional complexity** – adds separators, numbers, and symbols |

### ⚠️ Important: avoid predictable substitutions

Replacing letters with similar-looking numbers or symbols does not automatically make a password secure.

For example:

```text
P@ssw0rd!
```

This is still predictable because password-cracking tools account for common substitutions.

### Strong password best practices

- Use long passwords or passphrases.
- Choose unrelated, unpredictable words.
- Use a different password for every account.
- Avoid names, birthdays, and personal information.
- Avoid common phrases and keyboard patterns.
- Prefer randomly generated passwords when possible.

---

## 6. Password Managers

Remembering a different strong password for every account can be difficult.

A **password manager** solves this problem by securely storing passwords in an encrypted vault. It can also generate strong, random, unique passwords for different accounts.

### How it works

1. The user creates a master password.
2. The password manager uses it to protect access to the vault.
3. The manager stores the user's account credentials.
4. When needed, it can autofill login forms.
5. The user only needs to remember the master password.

### Examples

| Password Manager | Type |
|---|---|
| 1Password | Online / cloud-based |
| KeePass | Local / offline |

### Master Password

The master password is the main password used to access the password manager's vault. It is particularly important because it protects access to all the other stored credentials.

> ❓ **Question:** What is the name of the password you cannot forget when using a password manager?
>
> ✅ **Answer:** `Master Password`

---

## 7. Multi-Factor Authentication (MFA)

Even a strong password can be stolen through phishing, data breaches, or other attacks.

Multi-Factor Authentication (MFA) adds another layer of protection by requiring **two or more authentication factors** from different categories:

| Factor | Meaning | Examples |
|---|---|---|
| 🧠 **Something you know** | Information you remember | Password, PIN |
| 📱 **Something you have** | An item or device you possess | Phone, authenticator app, hardware security key |
| 👆 **Something you are** | A physical or biometric characteristic | Fingerprint, face recognition |

### Example: MFA protection

Imagine an attacker obtains an elf's SleighTrack password through a phishing email.

- **Without MFA:** the attacker may be able to log in using only the stolen password.
- **With MFA:** the attacker must also provide another authentication factor, such as a code from an authenticator app or approval from the user's device.

This significantly reduces the risk of unauthorized access when passwords are compromised.

> ⚠️ **Important:** MFA does not make phishing or password theft impossible. It makes account compromise more difficult by requiring an additional factor.

---

## 8. PassSec – Practical Challenges

Elf Robin created **PassSec**, an interactive game that demonstrates password attacks and defensive techniques.

The game contains three mini-challenges. Completing each challenge provides a flag.

### Challenge 1 – The Break-In

**Status:** ✅ Completed

**Flag:**

```text
THM{Ch3ckl1st_B34ts_H4ck3rs}
```

### Challenge 2 – The Stalker's Notebook

**Status:** ✅ Completed

**Flag:**

```text
THM{Y0ur_P0st5_4r3_Clu35}
```

### Challenge 3 – The Spare Key

**Status:** ✅ Completed

**Flag:**

```text
THM{MFA_St0ps_Br34ch3s}
```

These challenges reinforce the importance of password security, protecting personal information, and enabling MFA.

---

## 9. Final Answers

| # | Question | Answer |
|---|---|---|
| 1 | Which attacker technique reuses leaked passwords across multiple services? | `Credential Stuffing` |
| 2 | What is the name of the error involving passwords such as `qwerty` and `tyuiop`? | `Keyboard Walk Pattern` |
| 3 | What is the most important characteristic of a password? | `Length` |
| 4 | What is the password you cannot forget when using a password manager? | `Master Password` |
| 5 | What is the flag for The Break-In? | `THM{Ch3ckl1st_B34ts_H4ck3rs}` |
| 6 | What is the flag for The Stalker's Notebook? | `THM{Y0ur_P0st5_4r3_Clu35}` |
| 7 | What is the flag for The Spare Key? | `THM{MFA_St0ps_Br34ch3s}` |

---

## 10. Key Takeaways

The main lessons from Day 2 are:

1. **Length matters:** longer passwords are generally harder to crack when they are also unpredictable.
2. **Avoid predictable passwords:** common words, personal information, and keyboard patterns are easy targets.
3. **Never reuse passwords:** a breach on one website should not compromise other accounts.
4. **Use a password manager:** it helps generate and store unique passwords securely.
5. **Protect the master password:** it is the key to the password manager's vault.
6. **Enable MFA:** an additional authentication factor helps protect accounts even if passwords are stolen.

---

## 11. Conclusion

Day 2 demonstrated that password security is not simply about adding numbers and symbols to a password. It is about creating long, unpredictable, and unique credentials, storing them securely, and protecting accounts with additional authentication factors.

The PassSec challenges provided practical examples of how attackers exploit weak passwords and how defenders can reduce these risks.

### ✅ Day 2 completed.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
