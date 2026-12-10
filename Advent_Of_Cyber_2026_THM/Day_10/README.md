# 💉 Day 10: SQL Injection - Sneaking Through the Front Door

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | Web Security |
| **Topic** | SQL Injection (SQLi) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Accessing the Bank of Wareville Portal](#1-accessing-the-bank-of-wareville-portal)
3. [Understanding the Vulnerable SQL Query](#2-understanding-the-vulnerable-sql-query)
4. [Preparing the SQL Injection Payload](#3-preparing-the-sql-injection-payload)
5. [Bypassing Authentication](#4-bypassing-authentication)
6. [Retrieving the Flag](#5-retrieving-the-flag)
7. [Understanding How to Prevent SQL Injection](#6-understanding-how-to-prevent-sql-injection)
8. [Answers](#7-answers)
9. [Conclusion](#conclusion)

---

## Introduction

Day 10 focused on **SQL Injection (SQLi)**, a vulnerability that occurs when an application incorporates user input directly into SQL queries without properly separating data from executable SQL code.

The challenge involved the Bank of Wareville Admin Portal. The GET Bandits had reportedly bypassed its authentication mechanism, and the objective was to reproduce their technique to gain access to the admin dashboard and retrieve the flag.

> ℹ️ Unlike previous challenges, this one did not require an AttackBox or a virtual machine. Everything was performed directly through the browser using the provided web application.

---

## 1. Accessing the Bank of Wareville Portal

I started by opening the Bank of Wareville Admin Portal using the **View Site** button in the TryHackMe task.

The website presented a login form containing two fields:

- Username
- Password

However, there was something particularly interesting below the login form: a **Query Preview** panel.

> 🔍 This panel displayed the SQL query being constructed in real time as information was entered into the login fields — an important clue, since it allowed me to observe exactly how the application handled user input.

![Bank of Wareville login page and SQL query preview](login_SQL.png)

---

## 2. Understanding the Vulnerable SQL Query

A typical login mechanism might construct a SQL query similar to:

```sql
SELECT * FROM users
WHERE username = 'mcskidy'
AND password = 'letmein';
```

The application searches for a database record matching both the supplied username and password. If a matching record is returned, the application considers the authentication successful.

> 🚨 The problem occurs when user input is directly concatenated into the query without proper protection. An attacker can potentially insert SQL syntax into the input fields and change the meaning of the original query.

This vulnerability is known as **SQL Injection**.

---

## 3. Preparing the SQL Injection Payload

The objective was to bypass authentication without knowing a valid username or password.

| Field | Value |
|---|---|
| **Username** | `' OR 1=1 --` |
| **Password** | `bambambam` |

**Breakdown of the payload:**

| Part | Function |
|---|---|
| `'` | Closes the original SQL string |
| `OR 1=1` | Introduces a condition that is always true |
| `--` | Starts a SQL comment, causing the remaining part of the query to be ignored |

The resulting query was approximately:

```sql
SELECT * FROM users
WHERE username = '' OR 1=1 -- '
AND password = 'bambambam';
```

> 💡 Because `1=1` is always true, the condition no longer depends on a valid username. Additionally, the `--` comment prevents the remaining password condition from being evaluated — the application can receive database records without validating the supplied password.

---

## 4. Bypassing Authentication

After entering the payload, I inspected the Query Preview to ensure that the input was being inserted into the SQL query as expected.

I then clicked the **Log In** button.

> ✅ The injection worked, and I successfully bypassed the authentication mechanism without providing valid credentials. The application redirected me to the Bank of Wareville admin dashboard.

---

## 5. Retrieving the Flag

After successfully accessing the dashboard, I located the flag displayed on the page.

```text
THM{SN34K3D_P45T_TH3_FR0NT_D00R}
```

> 📂 The dashboard also contained information about the GET Bandits' Operation Files, including records of the endpoints they had been targeting across Wareville.

![Successful SQL injection authentication bypass and retrieved flag](bypassed_SQL_flag.png)

---

## 6. Understanding How to Prevent SQL Injection

The challenge also introduced the importance of **parameterized queries**, also known as prepared statements.

> ⚠️ The main problem with the vulnerable implementation is that it treats user input as part of the SQL query itself.

Parameterized queries solve this by separating the SQL statement from the values supplied by users.

**Vulnerable (direct concatenation):**

```sql
SELECT * FROM users
WHERE username = 'INPUT'
AND password = 'INPUT';
```

**Secure (parameterized):**

```sql
SELECT * FROM users
WHERE username = ?
AND password = ?;
```

The application then supplies the username and password as parameters, ensuring that user input is treated as **data** rather than executable SQL code.

> ✅ Even if someone enters `' OR 1=1 --`, the database treats it as an ordinary string value instead of executing it as part of the query.

---

## 7. Answers

| # | Question | Answer |
|---|---|---|
| 1 | What type of vulnerability allows attackers to manipulate SQL queries through user input? | `SQL Injection` |
| 2 | What is the flag displayed on the admin dashboard? | `THM{SN34K3D_P45T_TH3_FR0NT_D00R}` |
| 3 | What type of SQL query defence treats user input as data? | `Parameterized queries` |
| 4 | What is the name for the `--` sequence in SQL? | `Comment` |

---

## Conclusion

Day 10 demonstrated how a simple input field can become an entry point into an application's database when user input is not handled securely.

By using the SQL injection payload:

```sql
' OR 1=1 --
```

I successfully bypassed the Bank of Wareville authentication mechanism and accessed the admin dashboard without valid credentials.

> 💡 **The most important takeaway:** applications should never construct SQL queries by directly concatenating untrusted user input. Using parameterized queries and implementing proper authentication controls are essential measures for preventing SQL injection attacks.

### 🚩 Final flag:

```text
THM{SN34K3D_P45T_TH3_FR0NT_D00R}
```

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
