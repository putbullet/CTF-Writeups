# 💡 Day 15 – Who Turned Out the Lights?

| | |
|---|---|
| **Room** | [Who Turned Out the Lights?](https://tryhackme.com/room/networktrafficanalysis-aoc2026-f9nsphgbrg) |
| **Category** | Network Traffic Analysis |
| **Difficulty** | 🟢 Easy |
| **Platform** | TryHackMe Advent of Cyber 2026 |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Overview](#overview)
2. [Introduction to Wireshark](#1-introduction-to-wireshark)
3. [Practising with the Training Capture](#2-practising-with-the-training-capture)
4. [Investigating the Blackout](#3-investigating-the-blackout)
5. [Identifying the Attacker](#4-identifying-the-attacker)
6. [Finding the Flag](#5-finding-the-flag)
7. [Questions and Answers](#6-questions-and-answers)
8. [Key Takeaways](#7-key-takeaways)
9. [Flag](#flag)

---

## Overview

In this room, we used **Wireshark** to investigate a packet capture from the night Wareville experienced a blackout.

> 🎯 **Objective:** identify the GET Bandits' network activity, determine how they accessed the Wareville Power Grid administration interface, and recover the flag hidden in the captured traffic.

We first practised using Wireshark with a harmless capture before investigating the actual `blackout.pcapng` file.

---

## 1. Introduction to Wireshark

**Wireshark** is a network protocol analyzer that allows us to inspect captured network traffic packet by packet.

Its interface contains three main sections:

| Section | Description |
|---|---|
| 📋 **Packet List** | Displays captured packets and information such as source, destination, protocol, and packet details |
| 🔍 **Packet Details** | Shows the protocols and fields associated with a selected packet |
| 🔢 **Packet Bytes** | Displays the raw packet data in hexadecimal and ASCII |

### Important Concepts

| Concept | Description |
|---|---|
| **Packet** | A small unit of data transmitted across a network |
| **IP Address** | Identifies the source and destination of network traffic |
| **PCAP** | A saved recording of network traffic |
| **Display Filter** | Allows us to display only packets matching specific conditions |
| **HTTP Stream** | Reassembles an HTTP conversation between a client and server |
| **User-Agent** | Identifies the application or program making an HTTP request |

---

## 2. Practising with the Training Capture

Before investigating the actual incident, we opened `training.pcapng` from the `artefacts` folder.

### Filtering HTTP Traffic

We used the following display filter to show HTTP traffic:

```wireshark
http
```

This reduced the packet list to web requests and responses.

### Following an HTTP Stream

To inspect an entire HTTP conversation, we right-clicked an HTTP request and selected:

```text
Follow → HTTP Stream
```

This allowed us to read the request and server response together.

By inspecting the first HTTP request, we found the page title:

```html
<title>welcome</title>
```

![Following an HTTP stream in Wireshark](follow_http.png)

### Inspecting Login Credentials

We used the following display filter to find requests targeting the login endpoint:

```wireshark
http.request.uri == "/login"
```

> 🔑 The capture contained two login attempts. The first was rejected, while the second succeeded.

By expanding the following sections in Packet Details:

- Hypertext Transfer Protocol
- Authorization

Wireshark displayed the decoded credentials.

The successful login used:

```text
townhall:gingerbread
```

![Decoded login credentials in the training capture](user_pasword_login.png)

> ⚠️ This demonstrated how HTTP Basic Authentication credentials can be exposed in a packet capture. **Base64 encoding is not encryption.**

---

## 3. Investigating the Blackout

After completing the training exercise, we opened `blackout.pcapng` from the same artefacts folder.

We started by filtering HTTP traffic:

```wireshark
http
```

The packet list contained several requests, including:

- `GET /admin`
- `POST /admin/blackout`
- `GET /check-in?id=1`
- `GET /check-in?id=2`
- Additional check-in requests and other HTTP traffic

> 🔍 The `/admin/blackout` request was particularly interesting because it appeared to be associated with the action that switched off the power.

---

## 4. Identifying the Attacker

### Attacker User-Agent

We inspected the HTTP request headers and found the attacker's User-Agent:

```text
GET-Bandits/1.0
```

![Attacker User-Agent header](attacker_user_agent.png)

### Requested Blackout Page

By examining the request URI, we identified the page requested by the attacker:

```text
/admin/blackout
```

![Requested blackout admin page](requested_page_blackout.png)

### Identifying the Login Credentials

We inspected the HTTP Authorization header and its decoded Credentials field to identify the credentials used to access the Wareville Power Grid administration interface.

The credentials were:

```text
gridops:black0ut
```

![Decoded attacker credentials for the power grid admin interface](creds_blackout.png)

> ⚠️ The username and password were transmitted using HTTP Basic Authentication, which uses **Base64 encoding** rather than encryption.

---

## 5. Finding the Flag

After identifying the attacker's requests and credentials, we needed to locate the flag inside the captured traffic.

Instead of manually opening every HTTP stream, we used a Wireshark display filter to search packet contents for the flag prefix.

```wireshark
frame contains "THM{"
```

This searched packet contents for the string `THM{`.

![Filtering packet contents for the flag prefix](filter_flag.png)

We located the packet containing the flag and inspected the associated traffic using **Follow HTTP Stream**.

The relevant HTTP conversation revealed the flag:

```text
THM{gr1d_g03s_d3rk_1n_w4r3v1ll3}
```

---

## 6. Questions and Answers

| # | Question | Answer |
|---|---|---|
| 1 | What User-Agent is the attacker using? | `GET-Bandits/1.0` |
| 2 | What page did the attacker request to cut the power? | `/admin/blackout` |
| 3 | What credentials did the attacker use? | `gridops:black0ut` |
| 4 | What flag was found by following the streams? | `THM{gr1d_g03s_d3rk_1n_w4r3v1ll3}` |

---

## 7. Key Takeaways

- 🦈 Wireshark allows security analysts to inspect network traffic and investigate suspicious activity.
- 🔍 Display filters help reduce noise and focus on relevant protocols and packets.
- 🔗 Following HTTP streams makes it easier to reconstruct complete client-server conversations.
- 🏷️ HTTP headers such as User-Agent can help identify unusual applications or automated tools.
- ⚠️ HTTP Basic Authentication does not protect credentials through encryption. Without HTTPS, credentials can be exposed in captured traffic.
- 🚩 Searching packet contents can help locate sensitive information and flags without manually inspecting every packet.

---

## Flag

```text
THM{gr1d_g03s_d3rk_1n_w4r3v1ll3}
```

### ✅ Room completed: Advent of Cyber 2026 – Day 15.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
