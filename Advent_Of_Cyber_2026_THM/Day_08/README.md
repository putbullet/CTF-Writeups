# 🚪 Advent of Cyber 2026 – Day 08: The Hidden Door

| | |
|---|---|
| **Platform** | TryHackMe |
| **Room** | Advent of Cyber 2026 – Day 08 |
| **Topic** | Directory Brute-Forcing and Web Enumeration |
| **Author** | Soulaimane (putbullet) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#1-introduction)
2. [Understanding Directory Brute-Forcing](#2-understanding-directory-brute-forcing)
3. [Discovering the Admin Panel](#3-discovering-the-admin-panel)
4. [Accessing the Admin Login Page](#4-accessing-the-admin-login-page)
5. [Finding the Exposed Configuration File](#5-finding-the-exposed-configuration-file)
6. [Logging into the Admin Dashboard](#6-logging-into-the-admin-dashboard)
7. [Captured Flag](#7-captured-flag)
8. [Answers](#8-answers)
9. [Key Takeaways](#9-key-takeaways)
10. [Conclusion](#conclusion)

---

## 1. Introduction

In Day 8, McSkidy investigates The Wareville Gazette website after suspecting that the GET Bandits may target it.

> 🎯 **Objective:** discover hidden website directories, locate an exposed configuration file, and use the leaked credentials to access the admin panel.

This exercise introduced **directory brute-forcing** using Gobuster.

---

## 2. Understanding Directory Brute-Forcing

Websites contain pages and directories that are not necessarily linked from their homepage.

A hidden page can still be accessed directly if its URL is known. Directory brute-forcing automates the process of discovering these paths by testing a list of common directory and file names.

> 🔧 Gobuster performs this enumeration using a wordlist.

---

## 3. Discovering the Admin Panel

I started by running Gobuster against the target website using the common DIRB wordlist.

```bash
gobuster dir -u http://10.128.140.114 -w /usr/share/wordlists/dirb/common.txt
```

**Command breakdown:**

| Flag | Purpose |
|---|---|
| `gobuster dir` | Starts directory and file enumeration |
| `-u` | Specifies the target URL |
| `-w` | Specifies the wordlist used for the scan |

The scan revealed the following interesting path:

```text
/admin (Status: 301)
```

> 💡 The HTTP status code `301` indicates a permanent redirect. The discovered path was therefore worth investigating.

![Gobuster directory enumeration](gobuster_running.png)

---

## 4. Accessing the Admin Login Page

I opened the discovered path in the browser:

```text
http://10.128.140.114/admin
```

This redirected me to The Wareville Gazette's admin login page.

![Admin panel login page](admin_panel_login.png)

However, discovering the login page was not enough. I still needed valid credentials.

---

## 5. Finding the Exposed Configuration File

I ran Gobuster again, this time adding the `-x env` option to search for files with the `.env` extension.

```bash
gobuster dir -u http://10.128.140.114 -w /usr/share/wordlists/dirb/common.txt -x env
```

> 💡 The `-x env` option makes Gobuster test wordlist entries with the `.env` extension as well.

The scan discovered:

```text
/config.env (Status: 200)
```

> ✅ A `200` status code indicates that the server successfully returned the requested resource.

I retrieved the exposed configuration file using `curl`:

```bash
curl http://10.128.140.114/config.env
```

The file disclosed the CMS credentials:

```text
CMS_USERNAME=admin
CMS_PASSWORD=Gazette2026!
```

![Exposed config.env file and credentials retrieved using curl](admin_pasword_curl.png)

---

## 6. Logging into the Admin Dashboard

With the credentials recovered, I returned to the admin login page and entered:

| Field | Value |
|---|---|
| **Username** | `admin` |
| **Password** | `Gazette2026!` |

> ✅ The login was successful, granting access to The Wareville Gazette's administration dashboard.

![Admin dashboard after successful login](admin_dashboard.png)

---

## 7. Captured Flag

The dashboard revealed the following flag:

```text
THM{WEBSITE_HACKED001}
```

---

## 8. Answers

| # | Question | Answer |
|---|---|---|
| 1 | What is the hidden admin panel path? | `/admin` |
| 2 | What is the password disclosed in `config.env`? | `Gazette2026!` |
| 3 | What is the dashboard flag? | `THM{WEBSITE_HACKED001}` |

---

## 9. Key Takeaways

- 🔍 **Directory brute-forcing:** Gobuster can discover directories and files that are not linked publicly.
- 📋 **Wordlists:** they contain common names that enumeration tools test against a target.
- 🔢 **HTTP status codes:** `200` indicates a successful response, while `301` indicates a redirect and `403` indicates forbidden access.
- 📁 **File extensions:** Gobuster's `-x` option allows enumeration of specific file extensions.
- ⚠️ **Exposed configuration files:** files such as `.env` can disclose sensitive information, including usernames and passwords.
- 🛡️ **Security best practices:** sensitive configuration files should never be publicly accessible. Admin panels must be properly protected, and organizations should monitor suspicious enumeration activity.

---

## Conclusion

In this challenge, I used Gobuster to discover an unlinked admin panel on The Wareville Gazette website. By extending the enumeration to `.env` files, I found an exposed `config.env` file containing valid CMS credentials.

I used those credentials to log in and retrieve the dashboard flag.

### ✅ Day 08 completed!

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
