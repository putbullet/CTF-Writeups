# 🔓 Advent of Cyber 2026 – Day 21: The Final Stand Begins

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | Linux Privilege Escalation |
| **CVE** | CVE-2025-32463 (sudo `--chroot`) |
| **Target** | `techo-relay` (`10.128.181.242`) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Objective](#objective)
2. [Initial Access](#1-initial-access)
3. [System Enumeration](#2-system-enumeration)
4. [Vulnerability Research](#3-vulnerability-research)
5. [Exploitation](#4-exploitation)
6. [Root Access Verification](#5-root-access-verification)
7. [Retrieving the Flag](#6-retrieving-the-flag)
8. [Key Takeaways](#7-key-takeaways)
9. [Conclusion](#conclusion)

---

## Objective

> 🎯 Perform Linux privilege escalation on the compromised `techo-relay` machine and obtain root access by exploiting a vulnerable version of `sudo`.

---

## 1. Initial Access

Connected to the target machine using the provided SSH credentials:

```bash
ssh bandit-hunter@10.128.181.242
```

> 👤 The account used for the exercise was `bandit-hunter`.

---

## 2. System Enumeration

First, checked the current user's identity and group memberships:

```bash
id
```

The account had the following privileges:

```text
uid=1001(bandit-hunter) gid=1001(bandit-hunter) groups=1001(bandit-hunter)
```

Next, checked the installed version of `sudo`:

```bash
sudo --version
```

The machine was running:

```text
Sudo version 1.9.15p5
```

Checked the user's sudo permissions:

```bash
sudo -l
```

> 🚫 The system indicated that `bandit-hunter` was **not** permitted to execute commands through the normal sudo policy.

---

## 3. Vulnerability Research

The installed version of sudo was vulnerable to **CVE-2025-32463**, a local privilege-escalation vulnerability affecting sudo versions from `1.9.14` through `1.9.17`.

> ⚠️ The vulnerability involved the `--chroot` option (`-R`). Under vulnerable conditions, sudo could resolve certain configuration files inside an attacker-controlled directory before completing its normal policy checks.

By preparing a fake root directory containing a malicious `nsswitch.conf` configuration and a rogue shared library, an attacker could abuse this behavior to execute code with root privileges.

| | |
|---|---|
| **Relevant configuration file** | `/etc/nsswitch.conf` |
| **Fixed in sudo version** | `1.9.17p1` |

---

## 4. Exploitation

The challenge provided two files in the user's home directory:

| File | Purpose |
|---|---|
| `library.c` | C source code for the rogue shared library |
| `exploit.sh` | A script that prepares the fake root environment and triggers the vulnerability |

**The exploit uses the following general approach:**

1. Creates a controlled directory structure to act as a fake root.
2. Copies the necessary system configuration files.
3. Places a modified `nsswitch.conf` inside the fake environment.
4. Compiles `library.c` into a shared library.
5. Executes sudo with the vulnerable `--chroot` option to trigger the malicious library loading.

Executed the provided script:

```bash
cd ~
./exploit.sh
```

---

## 5. Root Access Verification

After successful exploitation, the shell should run with root privileges.

Verified the current identity:

```bash
id
```

**Expected result:**

```text
uid=0(root) gid=0(root) groups=0(root),1001(bandit-hunter)
```

> ✅ The UID of `0` confirms that the current process has root privileges.

---

## 6. Retrieving the Flag

With root access obtained, read the root flag:

```bash
cat /root/flag.txt
```

**Flag:**

```text
[INSERT YOUR ACTUAL FLAG HERE]
```

> ⚠️ Note: the source document has this flag as a placeholder rather than the actual captured value — swap it in once you have it.

---

## 7. Key Takeaways

- 🔐 Linux privilege escalation can occur when a privileged program contains flaws in how it handles configuration files and execution environments.
- 🔄 The `sudo` utility must be kept up to date because vulnerabilities can allow local users to bypass intended privilege restrictions.
- ⚠️ CVE-2025-32463 demonstrates how the `--chroot` option could be abused through attacker-controlled configuration files.
- 📄 The `nsswitch.conf` file plays an important role in how Linux resolves system information.
- ✅ Root access can be confirmed by checking whether the current user's UID is `0`.

---

## Conclusion

This challenge demonstrated a local privilege-escalation technique involving **CVE-2025-32463** and the vulnerable `sudo` chroot handling mechanism.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
