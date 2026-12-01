# Advent of Cyber 2026 – Day 1: Who's Home?

**Platform:** TryHackMe
**Room:** Who's Home?
**Difficulty:** Easy
**Estimated Time:** 30 minutes
**Category:** Windows Fundamentals / User Account Management
**Author:** Soulaimane (putbullet)
**Date:** December 1, 2026

---

## 1. Introduction

The first challenge of Advent of Cyber 2026 focuses on Windows user accounts, account permissions, and basic security auditing.

The scenario takes place in Wareville, where McSkidy discovers that someone may have accessed the workstation after the town was evacuated.

Even though the residents have left, their user accounts still exist on the workstation. This creates a security risk because an attacker could potentially use an abandoned account to access the machine.

The objective is to investigate the workstation, identify suspicious accounts, check their activity, and disable the account belonging to the intruder.

---

## 2. Task 4 – Setting the Scene

Before investigating the workstation, the room introduces a basic computer concept.

**Question:** What tells hardware what to do?

**Answer:** `Operating System`

An operating system manages the computer's hardware and software resources. It provides an interface between applications, users, and the underlying hardware.

Examples include:

- Windows
- Linux
- macOS
- Android

---

## 3. Task 5 – Keys to the Workshop

This task introduces Windows user accounts and the importance of managing them properly.

### 3.1 Understanding User Accounts

A user account identifies someone who accesses a computer.

Each account has:

- A username that identifies the user.
- A password used for authentication.
- Personal files and folders.
- Individual settings and preferences.
- Permissions that determine what the user can do.

One important security principle is that user accounts do not automatically disappear when their owners leave an organization.

Inactive accounts can become security risks if they remain accessible.

### 3.2 Types of Windows Accounts

Windows has two main account permission levels.

#### Standard User

A standard user can:

- Run applications.
- Access personal files.
- Modify personal settings.
- Perform normal daily activities.

However, standard users cannot normally make system-wide changes or manage other accounts.

#### Administrator

An administrator has elevated privileges and can:

- Install and remove software.
- Modify system-wide settings.
- Create and manage user accounts.
- Change account permissions.
- Disable other accounts.

Administrator accounts should be restricted to trusted users who genuinely need elevated privileges.

### 3.3 Windows User Groups

Windows uses groups to organize accounts and assign permissions.

Two important groups are:

| Group          | Description                                      |
|----------------|--------------------------------------------------|
| Users          | Contains standard user accounts.                 |
| Administrators | Contains accounts with administrative privileges.|

An account belonging to the Administrators group has extensive control over the machine.

**Question:** Which group gives an account full control of a Windows machine?

**Answer:** `Administrators`

### 3.4 Built-in Accounts

Windows also includes built-in accounts.

- **Administrator:** Intended for administrative operations and system recovery.
- **Guest:** Intended for temporary guest access.

These accounts are generally disabled or unused in normal environments.

Unexpected activity involving these accounts should be investigated.

### 3.5 Disabling vs. Deleting Accounts

Disabling an account prevents it from being used to authenticate without permanently deleting it.

This is useful when:

- An employee leaves an organization.
- An account is suspected of being compromised.
- An account is inactive.
- An investigation is ongoing.

Disabling an account preserves its existence and associated information, which can be useful during security investigations.

---

## 4. Task 6 – The Uninvited Guest

The main objective is to identify an unauthorized account on the Wareville Workstation.

The workstation runs ElfOS, which behaves similarly to Windows and uses the same Event IDs.

The investigation uses two important administrative tools:

- Local Users and Groups.
- Event Viewer.

### 4.1 Accessing the Workstation

First, click the green **View Site** button in the TryHackMe room.

Then:

1. Click **Power On**.
2. Wait for the workstation to start.
3. McSkidy automatically logs in using her administrator account.

The desktop provides access to the tools needed for the investigation.

### 4.2 Step 1 – Who Has Access?

The first step is to inspect the existing user accounts.

1. Double-click **Local Users and Groups**.
2. Open the **Users** folder.
3. Review the list of accounts.

This provides an overview of all accounts currently present on the workstation.

The important thing to remember is that an account can remain on a computer even after its owner has left.

Therefore, the presence of an account does not necessarily mean that it is legitimate.

### 4.3 Step 2 – Who Are the Admins?

Next, identify which accounts have administrative privileges.

1. In **Local Users and Groups**, open the **Groups** folder.
2. Double-click **Administrators**.
3. Review the group members.

This reveals which accounts have elevated privileges.

Administrative access is particularly important during an investigation because a compromised administrator account can give an attacker extensive control over the machine.

It is therefore necessary to compare the administrative accounts with the accounts identified in the following steps.

### 4.4 Step 3 – Who's New?

The next step is to identify accounts created on the workstation.

For this, we use Event Viewer.

1. Double-click **Event Viewer** on the desktop.
2. Open the **Security** log.
3. Click **Filter Current Log...**.
4. Enter the following Event ID: `4720`
5. Click **OK**.

Event ID 4720 records a user account creation event.

Click each event to inspect its details in the lower pane.

The event details help identify:

- The account responsible for creating the new account.
- The newly created account's username.
- The time at which the account was created.

Record the usernames of all newly created accounts.

**Important Event ID:**

| Event ID | Meaning                  |
|----------|--------------------------|
| 4720     | A user account was created. |

### 4.5 Step 4 – Who Was Active Last Night?

After identifying newly created accounts, the next objective is to investigate successful logins.

In Event Viewer:

1. Click **Filter Current Log...** again.
2. Replace the previous Event ID with: `4624`
3. Click **OK**.

Event ID 4624 records a successful login.

The investigation has a specific time window:

- Wareville was evacuated at **18:00 on November 30, 2026**.
- McSkidy logged in at **08:00 on December 1, 2026**.

Therefore, any successful login between these two times needs to be investigated.

For each relevant event:

1. Click the event.
2. Inspect the event details.
3. Identify the account associated with the successful login.
4. Record the username.

**Important Event ID:**

| Event ID | Meaning                |
|----------|------------------------|
| 4624     | A successful login occurred. |

> **Date format note:** The workstation uses the day/month format. For example, `01/12/2026` means December 1, 2026.

### 4.6 Step 5 – Check the Alibis

At this stage, there are several potential suspects.

The investigation has identified:

- Accounts that were recently created.
- Accounts that successfully logged in during the suspicious time window.
- Accounts with administrative privileges.

However, not every suspicious-looking account necessarily belongs to an attacker.

The next step is to investigate the context behind each account.

Open the following applications from the desktop:

- **Notice Board**
- **Mail**

Read the available information and compare it with the accounts identified in the previous steps.

The objective is to determine whether each account has a legitimate reason to exist or to have accessed the workstation.

For example, an account belonging to a newly recruited intern could be legitimate if the Notice Board or Mail confirms their arrival.

The same applies to other employees whose activity can be explained.

The account without a legitimate explanation is the potential intruder.

#### Confirmed legitimate identities

During the investigation, the following information was identified:

| Question                        | Answer |
|---------------------------------|--------|
| Who is the Employee of the Month? | Vihari |
| Who is the new intern?          | Buzz   |

These details help establish legitimate identities and provide context when investigating the accounts.

### 4.7 Step 6 – Lock Them Out

After comparing the account creation events, login events, administrative group membership, and available information from the Notice Board and Mail, the suspicious account can be identified.

The final action is to disable the imposter's account.

Follow these steps:

1. Return to **Local Users and Groups**.
2. Open the **Users** folder.
3. Locate the suspicious account.
4. Double-click the account.
5. Open the **General** tab.
6. Find the **Account is disabled** checkbox.
7. Tick the checkbox.
8. Click **Apply**.
9. Click **OK**.

<details>
<summary>Why disable the account instead of deleting it?</summary>

Disabling an account prevents further authentication while preserving the account itself.

During an incident investigation, preserving account information is useful because it can help investigators understand what happened.

</details>

If the correct account is selected, the workstation confirms the action and displays the flag.

### 4.8 Final Flag

<details>
<summary>Click to reveal the flag</summary>

`THM{b3tt1_d4ngs_l0ck3d_0ut}`

</details>

---

## 5. Answers Summary

| Question                                                | Answer                          |
|---------------------------------------------------------|---------------------------------|
| What tells hardware what to do?                         | Operating System                |
| Which group gives an account full control of a Windows machine? | Administrators          |
| Which tool shows a record of events on a Windows machine? | Event Viewer                  |
| What Event ID shows a successful login?                 | 4624                            |
| What Event ID indicates a new user account was created? | 4720                            |
| Who is the Employee of the Month?                       | Vihari                          |
| Who is the new intern?                                  | Buzz                            |
| What is the final flag?                                 | `THM{b3tt1_d4ngs_l0ck3d_0ut}`   |

---

## 6. What I Learned

This room introduced several important Windows administration and security concepts.

### User Account Management

User accounts should be reviewed regularly, especially when employees leave an organization.

Inactive accounts can become entry points for unauthorized access.

### Principle of Least Privilege

Users should receive only the permissions required to perform their responsibilities.

Administrative privileges should not be assigned unnecessarily.

### Windows Event Logging

Event Viewer is an important tool for investigating activity on Windows machines.

Two useful Event IDs from this room are:

- `4720`: User account creation.
- `4624`: Successful login.

These events can help investigators reconstruct account activity and identify suspicious behavior.

### Account Disabling

Disabling a suspicious account is a practical containment measure.

It prevents the account from being used while allowing its information to remain available for further investigation.

### Context Matters During Investigations

An account creation event or successful login does not automatically indicate malicious activity.

Security investigations require correlation between multiple sources of information.

In this challenge, the Event Viewer logs were combined with the Administrators group, the Notice Board, and Mail to distinguish legitimate users from the intruder.

---

## 7. Conclusion

Day 1 of Advent of Cyber 2026 provided a practical introduction to Windows user account management and basic security auditing.

The investigation demonstrated how an analyst can identify suspicious accounts by examining account permissions, creation events, login activity, and contextual information.

The most important takeaway is that account management is an essential part of endpoint security. Organizations should regularly review their accounts, remove unnecessary privileges, and disable accounts that are no longer required or are suspected of being compromised.

**Room completed: 100%**

**Author:** Soulaimane (putbullet)
