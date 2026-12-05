# 🔎 Day 05 – OSINT

| | |
|---|---|
| **Platform** | TryHackMe |
| **Room** | Advent of Cyber 2026 – Day 5 |
| **Topic** | Open Source Intelligence (OSINT) |
| **Difficulty** | 🟢 Easy |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Learning Objectives](#learning-objectives)
3. [What Is OSINT?](#1-what-is-osint)
4. [Investigating the Wareville Gazette](#2-investigating-the-wareville-gazette)
5. [Discovering Hidden Pages with robots.txt](#3-discovering-hidden-pages-with-robotstxt)
6. [Exploring the Contributor Archive](#4-exploring-the-contributor-archive)
7. [Extracting Information from PDF Metadata](#5-extracting-information-from-pdf-metadata)
8. [Connecting the Username to a Person](#6-connecting-the-username-to-a-person)
9. [Answers](#7-answers)
10. [Key Takeaways](#key-takeaways)
11. [Conclusion](#conclusion)

---

## Introduction

McSkidy investigates how attackers could have created highly personalized phishing emails for Wareville's residents. The emails contained details about people's lives, raising the question of whether this information had been stolen or gathered from publicly available sources.

The investigation focuses on the Wareville Gazette website to discover what information can be found through OSINT techniques.

---

## Learning Objectives

- [x] Understand what OSINT is and why attackers use it.
- [x] Discover pages that are not directly linked from a website.
- [x] Extract useful information from file metadata.
- [x] Connect an online username to a real person.

---

## 1. What Is OSINT?

**OSINT (Open Source Intelligence)** is the process of collecting and analyzing information from publicly available sources.

It does not necessarily involve hacking or accessing private systems. Information can be gathered from sources such as:

- 🌐 Public websites and company pages
- 👥 Social media profiles
- 📄 Public documents and reports
- 🔍 Search engine results
- 🗂️ File metadata

> ⚠️ Attackers can use this information to learn about their targets and create convincing, personalized phishing messages.

---

## 2. Investigating the Wareville Gazette

I started by visiting the Wareville Gazette website:

```text
http://10.130.187.250/
```

The homepage contained several navigation links, including the staff page, harbour page, council page, and notices page. It also displayed information about people working for the newspaper and their articles.

This provided an initial source of information about the Gazette's staff.

![Wareville Gazette homepage](01-gazette-homepage.png)

---

## 3. Discovering Hidden Pages with robots.txt

I checked the website's `robots.txt` file:

```text
http://10.130.187.250/robots.txt
```

**Contents:**

```text
User-agent: *
Allow: /
Disallow: /archive/
```

The file tells search engine crawlers which paths they should avoid indexing.

> 🔑 **Important discovery:** `Disallow: /archive/` revealed the existence of an `/archive/` directory that was not linked from the public homepage.

> ⚠️ **Note:** `robots.txt` is **not** a security mechanism. Disallowing a path does not prevent visitors from accessing it directly.

> ✅ **Answer:** `robots.txt`

---

## 4. Exploring the Contributor Archive

I visited the discovered directory:

```text
http://10.130.187.250/archive/
```

The archive contained contributor information that was not directly exposed through the main website. It mapped usernames to staff members and provided background information about their roles.

**Particularly relevant entry:**

| Username | Staff member | Role |
|---|---|---|
| `jfrostwood` | Jamie Frostwood | Features Editor |

The archive also contained a link to the Gazette's annual report:

```text
/archive/WarevilleGazetteAnnualReport2025.pdf
```

![Contributor archive](02-contributor-archive.png)

---

## 5. Extracting Information from PDF Metadata

I opened the annual report:

```text
http://10.130.187.250/archive/WarevilleGazetteAnnualReport2025.pdf
```

Instead of relying only on the visible report content, I inspected its PDF source and metadata.

The PDF's information dictionary contained:

```text
/Author (jfrostwood)
```

This revealed the username stored as the document's author.

> 💡 PDF metadata can expose information such as the author, title, creation date, modification date, and software used to create a document.

![PDF source showing author metadata](03-pdf-source-metadata.png)

> ✅ **Answer:** `jfrostwood`

---

## 6. Connecting the Username to a Person

The final step was to cross-reference the username found in the PDF metadata with the contributor archive.

| Field | Value |
|---|---|
| **Username** | `jfrostwood` |
| **Full name** | Jamie Frostwood |
| **Position** | Features Editor |

Therefore, the report's author was **Jamie Frostwood**.

> ✅ **Answer:** `Jamie Frostwood`

### 🧭 Investigation Chain

```text
Gazette website
      │
      ▼
robots.txt  ──►  /archive/ discovered
      │
      ▼
Contributor archive  ──►  username ↔ staff mapping
      │
      ▼
Annual report PDF  ──►  metadata: /Author (jfrostwood)
      │
      ▼
Cross-reference  ──►  Jamie Frostwood, Features Editor
```

---

## 7. Answers

| # | Question | Answer |
|---|---|---|
| 1 | Name of the file that tells search engines which pages to skip | `robots.txt` |
| 2 | Username stored in the report's metadata | `jfrostwood` |
| 3 | Gazette staff member associated with that username | `Jamie Frostwood` |

---

## Key Takeaways

- OSINT uses publicly available information to build intelligence about people and organizations.
- `robots.txt` can reveal interesting paths and directories, but it does not restrict access.
- Publicly accessible directories may expose information that is not linked from a website's homepage.
- File metadata can reveal details that are not visible in the document itself.
- Combining information from multiple sources can help connect an online username to a real person.

---

## Conclusion

This investigation demonstrated how seemingly harmless public information can be combined to reveal useful details about an organization and its employees.

The chain was straightforward: inspect the website, discover the archive through `robots.txt`, inspect the annual report's metadata, and correlate the extracted username with the contributor archive.

### ✅ No exploitation was required. The information was already publicly accessible.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
