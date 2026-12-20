# 🔌 Day 20 – Casing the Joint

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | Network Security |
| **Difficulty** | 🟢 Easy |
| **Target IP** | `10.128.159.29` |
| **Tools** | Nmap, Netcat (`nc`), cURL |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Initial TCP Port Scan](#1-initial-tcp-port-scan)
3. [Inspecting the Power Grid Dashboard](#2-inspecting-the-power-grid-dashboard)
4. [Service Detection on Port 8080](#3-service-detection-on-port-8080)
5. [Banner Grabbing on Port 3000](#4-banner-grabbing-on-port-3000)
6. [UDP Service Discovery](#5-udp-service-discovery)
7. [Port Knocking](#6-port-knocking)
8. [Accessing the Hidden Control Channel](#7-accessing-the-hidden-control-channel)
9. [Final Answers](#final-answers)
10. [Conclusion](#conclusion)

---

## Introduction

In this challenge, the objective was to investigate a compromised power grid server, identify its exposed services, discover a hidden control channel, and gain access through port knocking.

> 🎯 The investigation involved TCP scanning, service detection, banner grabbing, UDP scanning, and executing a specific port-knocking sequence.

---

## 1. Initial TCP Port Scan

I started with a basic Nmap scan to identify the most common open TCP ports.

```bash
nmap 10.128.159.29
```

**The scan revealed four open TCP ports:**

| Port | State | Service |
|---|---|---|
| 22/tcp | Open | SSH |
| 80/tcp | Open | HTTP |
| 3000/tcp | Open | PPP |
| 8080/tcp | Open | HTTP Proxy |

> ✅ **Question 1:** How many TCP ports were open on the initial scan? → **Answer:** `4`

I then performed a full TCP port scan to identify services running on less common ports.

```bash
nmap -p- 10.128.159.29
```

The scan revealed another interesting result:

```text
1225/tcp filtered
```

> 🔒 Port 1225 appeared to be protected by a firewall, suggesting that access might require an additional step.

![Full TCP port scan showing port 1225 filtered](open_TCP_ports.png)

---

## 2. Inspecting the Power Grid Dashboard

Next, I inspected the web application running on port 80.

```bash
curl -s http://10.128.159.29
```

The HTML source contained an interesting comment:

```html
<!-- grid relay still broadcasting on UDP 40311, kill it later -->
```

> 🔍 This revealed the existence of a UDP service on port `40311`.

---

## 3. Service Detection on Port 8080

I used Nmap's service detection option to identify the software running on port 8080.

```bash
nmap -sV -p 8080 10.128.159.29
```

The result identified the service as:

```text
8080/tcp open  http-proxy  GridManager/1.6.1
```

> ✅ **Question 2:** What version string does the service on port 8080 report? → **Answer:** `GridManager 1.6.1`

---

## 4. Banner Grabbing on Port 3000

I connected directly to port 3000 using Netcat to retrieve the service banner.

```bash
nc 10.128.159.29 3000
```

> 🔍 The service identified itself as `Techo-Relay v3.1` and exposed credentials-related information in its greeting.

The banner revealed the following flag:

```text
THM{b4nd1t_c0mms_l3ak3d}
```

![Netcat banner and flag from port 3000](nmap_3_ports_and_flag_nc.png)

> ✅ **Question 3:** What flag does the Techo-relay service on port 3000 reveal in its banner? → **Answer:** `THM{b4nd1t_c0mms_l3ak3d}`

---

## 5. UDP Service Discovery

The dashboard's HTML comment pointed to UDP port 40311. I scanned that specific port using Nmap with service detection and default scripts.

```bash
sudo nmap -sUVC -p 40311 10.128.159.29
```

> 📡 The service responded with a message identifying itself as the **Grid Relay Beacon**.

More importantly, its response revealed the port-knocking sequence:

```text
24, 12, 2026
```

> 🔑 It also confirmed that the restricted control channel was running on TCP port **1225**.

> ✅ **Question 4:** What is the port-knock sequence? → **Answer:** `24, 12, 2026`

---

## 6. Port Knocking

> ℹ️ **Port knocking** is a technique in which a firewall monitors connection attempts to specific ports. A valid sequence of connection attempts triggers a firewall rule that grants access to a protected service.

Based on the beacon's message, I executed the three knocks in the required order:

```bash
nmap -Pn -n -p 24 10.128.159.29 && \
nmap -Pn -n -p 12 10.128.159.29 && \
nmap -Pn -n -p 2026 10.128.159.29
```

After completing the sequence, I checked whether TCP port 1225 had become accessible.

```bash
nmap -Pn -n -p 1225 10.128.159.29
```

> ✅ The result confirmed that the port was now open.

```text
1225/tcp open  slinkysearch
```

![Port knocking sequence and successful opening of port 1225](port_sequence_and1225.png)

> ✅ **Question 5:** Which TCP port opens after a successful knock? → **Answer:** `1225`

---

## 7. Accessing the Hidden Control Channel

With port 1225 accessible, I connected to the service using Netcat.

```bash
nc 10.128.159.29 1225
```

> 🚩 The service returned Techo's relay confirmation message and revealed the final flag:

```text
THM{f0und_th3_w4y_1n}
```

> ✅ **Question 6:** What is the final flag from the uncovered service? → **Answer:** `THM{f0und_th3_w4y_1n}`

![Question 3 evidence](question_3.png)

---

## Final Answers

| # | Question | Answer |
|---|---|---|
| 1 | Initial open TCP ports | `4` |
| 2 | Port 8080 version | `GridManager 1.6.1` |
| 3 | Port 3000 flag | `THM{b4nd1t_c0mms_l3ak3d}` |
| 4 | Port-knocking sequence | `24, 12, 2026` |
| 5 | Port opened after knocking | `1225` |
| 6 | Final flag | `THM{f0und_th3_w4y_1n}` |

---

## Conclusion

This challenge demonstrated how methodical network reconnaissance can reveal services that are not immediately accessible.

> 💡 By combining Nmap TCP and UDP scans, service detection, Netcat banner grabbing, and port knocking, I identified the hidden control channel and successfully accessed the protected service.

### ✅ Day 20 completed!

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
