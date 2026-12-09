# 🎟️ Day 9: The Coat Check

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | Web Security |
| **Topic** | Insecure Direct Object Reference (IDOR) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Establishing the Connection](#1-establishing-the-connection)
3. [Accessing the Subscriber Portal](#2-accessing-the-subscriber-portal)
4. [Identifying the Vulnerable Parameter](#3-identifying-the-vulnerable-parameter)
5. [Exploiting the IDOR Vulnerability](#4-exploiting-the-idor-vulnerability)
6. [Retrieving the Flag](#5-retrieving-the-flag)
7. [Understanding the Vulnerability](#6-understanding-the-vulnerability)
8. [Conclusion](#conclusion)

---

## Introduction

Day 9 introduced the concept of **Insecure Direct Object Reference (IDOR)**, a common web application vulnerability that occurs when an application allows users to access objects belonging to other users by manipulating identifiers without properly checking permissions.

The challenge focused on the Gazette subscriber portal, where McSkidy's account was accessible through a numerical identifier in the URL.

> 🎯 **Objective:** identify the vulnerable parameter, manipulate it to access another subscriber's account, and retrieve a flag stored in the head of security's account notes.

---

## 1. Establishing the Connection

I started by launching the TryHackMe target machine and connecting to the lab environment.

After establishing the connection, I verified that the SSH session was active and that the environment was ready.

![SSH connection established](ssh_established.png)

---

## 2. Accessing the Subscriber Portal

The next step was to open the Gazette subscriber portal and log in using the credentials provided in the challenge.

**Credentials:**

| Field | Value |
|---|---|
| **Username** | `mcskidy` |
| **Password** | `h0meAl0ne2026` |

After successfully authenticating, I was redirected to McSkidy's subscriber account page.

The page displayed personal account information, including her name, subscription details, address, and private account notes.

![Subscriber portal login page](Login_page.png)

---

## 3. Identifying the Vulnerable Parameter

After logging in, I inspected the URL in the browser's address bar. It followed this structure:

```http
http://10.130.138.162/account.php?user_id=54
```

The important part was:

```text
user_id=54
```

| Element | Meaning |
|---|---|
| `user_id` | The parameter controlling which account is displayed |
| `54` | McSkidy's account identifier |

> 🔑 **Key observation:** instead of determining the requested account exclusively from the authenticated session, the application appeared to rely on a **user-controlled identifier** supplied in the URL.

---

## 4. Exploiting the IDOR Vulnerability

To test whether the application properly enforced access control, I modified the `user_id` parameter.

| | Value |
|---|---|
| Original | `user_id=54` |
| Modified | `user_id=1` |

After pressing Enter to send the modified request, the application loaded **another subscriber's account** instead of denying access.

> 🚨 This demonstrated the IDOR vulnerability: although I was authenticated as McSkidy, the application allowed me to access an account belonging to another user simply by changing its identifier.

---

## 5. Retrieving the Flag

The challenge explained that the oldest account belonged to the Gazette's **head of security**.

Since account identifiers were sequential, I accessed account number `1`:

```http
http://10.130.138.162/account.php?user_id=1
```

I inspected the account information and its private notes. The flag was stored directly in the head of security's account notes.

![Account ID 1 showing the flag](changed_id_1_flag.png)

**Flag:**

```text
THM{n3v3r_ch3ck3d_th3_t1ck3t}
```

---

## 6. Understanding the Vulnerability

The vulnerability occurred because the application failed to perform proper authorization checks.

### Two security concepts

| Concept | Meaning |
|---|---|
| 🪪 **Authentication** | Determines *who* the user is. In this challenge, McSkidy successfully authenticated using her own credentials. |
| 🔐 **Authorization** | Determines *whether* the authenticated user is allowed to access a particular resource. The application failed to verify whether McSkidy was authorized to access account `1`. |

> ⚠️ The application trusted the `user_id` parameter without checking whether the requested account belonged to the currently authenticated user — allowing an authenticated user to retrieve other subscribers' private information.

### Why Is This Dangerous?

If an attacker can enumerate sequential identifiers, they may be able to access a large number of records, potentially exposing:

- 🧑 Names and personal details
- 🏠 Home addresses
- 📋 Subscription information
- 📝 Private account notes
- 🔒 Other sensitive customer information

### How Can Developers Prevent IDOR?

1. Perform server-side authorization checks for every object access.
2. Verify that the authenticated user has permission to access the requested resource.
3. Never rely on hidden identifiers or unpredictable IDs as a replacement for authorization.
4. Apply access-control policies consistently across all endpoints.
5. Test applications for unauthorized access to other users' resources.

---

## Conclusion

Day 9 demonstrated how a seemingly harmless numerical parameter in a URL can expose sensitive information when proper authorization checks are missing.

> 💡 **The important lesson:** successfully logging in does not automatically grant access to every resource in an application.

### 🚩 Final flag:

```text
THM{n3v3r_ch3ck3d_th3_t1ck3t}
```

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
