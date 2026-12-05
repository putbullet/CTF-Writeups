# 🐧 Day 4 – Linux System Administration

| | |
|---|---|
| **Platform** | TryHackMe – Advent of Cyber 2026 |
| **Room** | Linux System Administration |
| **Difficulty** | 🟢 Easy |
| **Author** | Soulaimane (putbullet) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Connecting to the Machine](#1-connecting-to-the-machine)
3. [Identifying the Machine](#2-identifying-the-machine)
4. [Checking System Uptime](#3-checking-system-uptime)
5. [Investigating the Old Notes](#4-investigating-the-old-notes)
6. [Inspecting the System](#5-inspecting-the-system)
7. [Investigating Running Services](#6-investigating-running-services)
8. [Investigating the ECTO1 Application](#7-investigating-the-ecto1-application)
9. [Final Flag](#8-final-flag)
10. [Key Takeaways](#key-takeaways)
11. [Conclusion](#conclusion)

---

## Introduction

In this challenge, McSkidy investigates an old machine in the Wareville Data Centre after discovering that it had been left running with old credentials.

> 🎯 **Objective:** explore the Linux filesystem, inspect files, retrieve system information, investigate running services, and uncover information left behind on the machine.

---

## 1. Connecting to the Machine

The first step was connecting to the target machine through SSH using the credentials provided by TryHackMe.

```bash
ssh mcskidy@10.128.184.197
```

After entering the password, the SSH connection was established successfully.

![Successful SSH connection](01-ssh-connection.png)

---

## 2. Identifying the Machine

Once connected, I used three basic Linux commands to identify the current user, hostname, and working directory.

```bash
whoami
hostname
pwd
```

**Results:**

```text
mcskidy
ECTO1-WEB
/home/mcskidy
```

| Command | Result | Meaning |
|---|---|---|
| `whoami` | `mcskidy` | Current user |
| `hostname` | `ECTO1-WEB` | Machine name |
| `pwd` | `/home/mcskidy` | Current directory (home) |

![System identification](02-system-identification.png)

---

## 3. Checking System Uptime

To determine how long the machine had been running, I used:

```bash
uptime -p
```

**Result:**

```text
up 397 days, 16 hours, 51 minutes
```

> ⏱️ This is a particularly long uptime, suggesting that the machine had been left running for a considerable period without a reboot.

![System uptime](03-system-uptime.png)

---

## 4. Investigating the Old Notes

Inside the home directory, I found a file named `notes.txt`.

```bash
ls
cat notes.txt
```

The notes contained several entries documenting the development of a small project.

**Interesting observations:**

- The developer initially considered naming the project **ELIZA**.
- They also considered **TECHNO** before eventually choosing **ECTO1**.
- The developer mentioned using regular expressions because the branching logic was becoming difficult to manage.
- The final note, dated **November 30**, mentioned leaving everything running before the holidays.

> 📝 The notes helped establish the history and purpose of the machine.

![Old notes](04-old-notes.png)

---

## 5. Inspecting the System

The next step was checking the operating system and available system resources.

### 5.1 Operating System

```bash
lsb_release -a
```

```text
Distributor ID: Ubuntu
Description:    Ubuntu 24.04.4 LTS
Release:        24.04
Codename:       noble
```

### 5.2 Memory Usage

```bash
free -h
```

The machine had approximately **435 MiB** of total memory.

### 5.3 Disk Usage

```bash
df -h
```

| Metric | Value |
|---|---|
| Total size (root filesystem) | 20 GB |
| Used | ~17 GB |
| Available | ~2.5 GB |

### 📊 System Summary

| Property | Value |
|---|---|
| Hostname | `ECTO1-WEB` |
| User | `mcskidy` |
| OS | Ubuntu 24.04.4 LTS (noble) |
| Uptime | 397 days, 16 hours, 51 minutes |
| Memory | ~435 MiB |
| Disk | 20 GB total, ~17 GB used, ~2.5 GB free |

---

## 6. Investigating Running Services

I checked the overall system status:

```bash
systemctl status
```

> ⚠️ The machine reported a **degraded** state, with one failed unit.

I then investigated the Apache web server:

```bash
systemctl status apache2
```

> ✅ Apache was **active and running**. This indicated that the machine was hosting a web service.

---

## 7. Investigating the ECTO1 Application

Since Apache was running, I explored the web server's directory.

```bash
cd /var/www/
ls
```

The directory contained:

```text
ecto1
html
```

I entered the ECTO1 directory:

```bash
cd ecto1
ls
```

Three files were present:

```text
call-ecto1.sh
index.html
quotes.txt
```

> 🔍 The `call-ecto1.sh` file was particularly interesting, as it contained the application's Bash script.

### 🔑 Finding the Secret

Instead of manually reading the entire script, I used `grep` to search for the flag prefix `THM`:

```bash
grep THM /var/www/ecto1/call-ecto1.sh
```

The command located the secret directly inside the script.

![Hidden secret](08-hidden-secret.png)

The script revealed that the application was a **simple rule-based chatbot**. It used regular expressions to recognize specific keywords and return predefined responses.

---

## 8. Final Flag

**Status:** ✅ Completed

```text
THM{m3rry_chr1stm4s_mcsk1dy}
```

---

## Key Takeaways

This room provided practical experience with basic Linux system administration and investigation.

### Key commands covered

| Command | Purpose |
|---|---|
| `ssh` | Connect to a remote machine |
| `whoami` | Display the current user |
| `hostname` | Display the machine's hostname |
| `pwd` | Display the current working directory |
| `ls` | List directory contents |
| `cat` | Display file contents |
| `uptime -p` | Display system uptime |
| `lsb_release -a` | Identify the Linux distribution and version |
| `free -h` | Display memory usage |
| `df -h` | Display filesystem disk usage |
| `systemctl status` | Check system service status |
| `grep` | Search for matching text inside files |

---

## Conclusion

Day 4 was a practical introduction to investigating a Linux machine through its terminal.

By exploring the filesystem, reading old notes, checking system information, inspecting services, and searching application files with `grep`, I was able to understand the machine's environment and retrieve the hidden flag.

### ✅ The investigation is complete.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
