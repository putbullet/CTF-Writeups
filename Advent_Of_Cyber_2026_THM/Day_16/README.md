# Advent of Cyber 2026 – Day 16: SSH Investigation

## Objective
The objective of this challenge was to investigate suspicious SSH authentication activity on a Linux machine, identify evidence of a password brute-force attack, and determine which account was successfully accessed.

## 1. Initial Access
Connected to the provided Linux machine using SSH:

```bash
ssh analyst@10.130.154.202
```

Used the credentials provided by the room:
- **Username:** `analyst`
- **Password:** `Analyst123!`

After connecting, checked the current user's identity:

```bash
id
```

The output confirmed that the account had UID `1002`.

## 2. Understanding SSH Authentication
SSH (Secure Shell) provides encrypted remote access to systems. It commonly supports two authentication methods:
- **Password authentication:** The user authenticates using a username and password.
- **Public-key authentication:** The client proves possession of a private key corresponding to a public key configured on the server.

Because password authentication can be targeted by repeated login attempts, exposed SSH services are common targets for brute-force attacks.

## 3. Investigating Authentication Logs
The investigation focused on the previous authentication log:

```text
/var/log/auth.log.1
```

To identify failed SSH authentication attempts, searched for failed-password entries:

```bash
grep "Failed password" /var/log/auth.log.1
```

To extract the usernames targeted by the attacker:

```bash
grep "Failed password" /var/log/auth.log.1 | grep -oP 'for (invalid user )?\K\S+' | sort -u
```

The investigation identified three targeted accounts:
- `it-admin`
- `it-backup`
- `it-support`

## 4. Identifying the Attacker
By examining the failed authentication entries, identified the source IP address responsible for the suspicious attempts:

```text
192.168.130.54
```

The repeated attempts against multiple accounts indicated password-guessing activity consistent with an SSH brute-force attack.

## 5. Confirming Successful Authentication
To determine whether the attacker eventually obtained access, searched the authentication log for successful password authentication:

```bash
grep "Accepted password" /var/log/auth.log.1
```

The log revealed a successful login to the `it-support` account.

The first successful authentication was recorded at:

```text
2026-07-28 10:27:29
```

This provided evidence that the brute-force activity had resulted in a successful account compromise.

## 6. Understanding the Brute-Force Tool
The tool associated with SSH password brute-forcing in this challenge was **Hydra**.

Hydra is a network login-cracking tool capable of testing supplied username and password combinations against supported authentication services.

A basic SSH example is:

```bash
hydra -l username -P passwords.txt ssh://server_ip
```

Where:
- `-l` specifies a single username.
- `-P` specifies a password list.
- `ssh://server_ip` identifies the SSH service and target.

## 7. Key Findings

| Investigation Item | Finding |
| :--- | :--- |
| Initial account | `analyst` |
| UID | `1002` |
| Attack type | SSH password brute-force |
| Attacker IP | `192.168.130.54` |
| Targeted accounts | `it-admin`, `it-backup`, `it-support` |
| Successfully accessed account | `it-support` |
| First successful login | `2026-07-28 10:27:29` |
| Brute-force tool | Hydra |

## 8. Key Takeaways
- Authentication logs are valuable sources of evidence during Linux security investigations.
- Repeated failed SSH logins can indicate password brute-force activity.
- Comparing failed and accepted authentication entries helps determine whether an attack succeeded.
- Strong passwords, SSH key authentication, rate limiting, and tools such as Fail2ban can help reduce exposure to SSH brute-force attacks.
- Monitoring authentication logs is essential for detecting suspicious access attempts.

## Conclusion
This challenge demonstrated how to investigate SSH authentication logs, identify a brute-force attack, trace its source IP address, and confirm that the attacker successfully accessed the `it-support` account.
