# ☁️ Advent of Cyber 2026 – Day 23: IAM Home Alone

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | AWS IAM & Lambda |
| **Region** | US East (N. Virginia) — `us-east-1` |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Overview](#overview)
2. [Enumerating IAM Users](#1-enumerating-iam-users)
3. [Inspecting the Temporary User's Permissions](#2-inspecting-the-temporary-users-permissions)
4. [Assuming the Audit Role](#3-assuming-the-audit-role)
5. [Investigating the S3 Vault](#4-investigating-the-s3-vault)
6. [Assuming the Operations Role](#5-assuming-the-operations-role)
7. [Finding the Power Plant Lambda Function](#6-finding-the-power-plant-lambda-function)
8. [Understanding the Lambda Function](#7-understanding-the-lambda-function)
9. [Unlocking the Power Plant](#8-unlocking-the-power-plant)
10. [Final Flag](#9-final-flag)
11. [Key Takeaways](#10-key-takeaways)

---

## Overview

Day 23 focuses on **AWS Identity and Access Management (IAM)** and **AWS Lambda**.

> 🎯 **Objective:** investigate a compromised cloud environment, enumerate IAM users and roles, assume roles with different permissions, retrieve an access code from an S3 bucket, and use it to unlock a Power Plant through a Lambda function.

> 💡 The challenge demonstrates how excessive or poorly understood IAM permissions can allow an attacker to move between identities and access cloud resources.

---

## 1. Enumerating IAM Users

After generating the AWS environment through TryHackMe, I opened the AWS Management Console using the provided temporary credentials.

The environment was configured in the **US East (N. Virginia)** region (`us-east-1`).

I navigated to **IAM → Users** to enumerate the available identities.

**The console displayed six IAM users:**

- `000000000000`
- `111111111111`
- `882961513944`
- `echo`
- `mcskidy`
- `techo`

![IAM console displaying the six available users](6_users.png)

> ✅ **Answer:** 6 IAM users

---

## 2. Inspecting the Temporary User's Permissions

I selected the temporary IAM user, `882961513944`, and opened its **Permissions** tab.

The user had an attached customer-managed policy named `TempUserPolicy`, along with a permissions boundary named `Room9923-LearnerBoundary`.

**Inspecting the policy revealed several relevant IAM permissions, including:**

- `iam:ListUsers` and `iam:GetUser`
- `iam:ListRoles`
- `iam:GetRole`
- `iam:ListRolePolicies` and `iam:GetRolePolicy`
- `sts:AssumeRole`

> 🔑 Most importantly, the policy explicitly allowed assuming two roles:
>
> - `PowerPlantAuditRole`
> - `PowerPlantOpsRole`

The first role identified was `PowerPlantAuditRole`.

---

## 3. Assuming the Audit Role

Using the AWS account menu, I selected **Switch Role** and entered the following information:

| Field | Value |
|---|---|
| **Account ID** | `882961513944` |
| **Role name** | `PowerPlantAuditRole` |
| **Display name** | `Auditor` |

> ✅ After switching successfully, the AWS console displayed the `Auditor` identity.

This allowed me to continue investigating the resources accessible through the audit role.

---

## 4. Investigating the S3 Vault

I opened the Amazon S3 service and discovered a bucket named:

```text
wareville-powerplant-vault-882961513944
```

Inside the bucket, I found two relevant files.

### 4.1 Retrieving the Access Code

I opened `password.txt` and downloaded the object to inspect its contents.

The file contained:

```text
TechoWasHere99
```

![Contents of password.txt containing the Power Plant access code](password_txt.png)

> 🔑 **Access code:** `TechoWasHere99`

### 4.2 Discovering the Operations Role

I then opened `ops-access.txt`.

Its contents identified the second IAM role:

```text
Ops role for PowerPlant systems: PowerPlantOpsRole
```

![Contents of ops-access.txt revealing the operations role](ops_access_txt.png)

> 🔑 **Second role:** `PowerPlantOpsRole`

---

## 5. Assuming the Operations Role

The next step was to switch from the audit identity to the operations identity.

I selected **Switch Role** again and entered:

| Field | Value |
|---|---|
| **Account ID** | `882961513944` |
| **Role name** | `PowerPlantOpsRole` |
| **Display name** | `Ops` |

> ✅ After switching, the AWS console displayed `PowerPlantOpsRole` as the active identity.

This role provided the permissions required to interact with the Power Plant control function.

![AWS console showing the operations role and the corresponding task](task3.png)

---

## 6. Finding the Power Plant Lambda Function

I searched for **Lambda** using the AWS console search bar and opened the Lambda service.

Under Functions, I located:

```text
PowerPlantUnlock
```

The function's ARN was:

```text
arn:aws:lambda:us-east-1:882961513944:function:PowerPlantUnlock
```

I opened the function and selected the **Test** tab to create a new test event named:

```text
UnlockPowerPlant
```

### 6.1 Testing Without an Access Code

Initially, I cleared the event JSON and invoked the function with an empty object:

```json
{}
```

> 🚫 The function executed successfully, but returned an access-denied response:

```json
{
  "status": "ACCESS DENIED",
  "message": "Invalid or missing access code. PowerPlant systems remain locked.",
  "components": [
    "[ ] Reactor Core - LOCKED",
    "[ ] Cooling System - LOCKED",
    "[ ] Turbine Control - LOCKED",
    "[ ] Main Gate - LOCKED",
    "[ ] Security Doors - LOCKED"
  ]
}
```

> ℹ️ This confirmed that the function required a valid access code before unlocking the Power Plant.

---

## 7. Understanding the Lambda Function

Before modifying the test event, I inspected the function's Python source code (`index.py`).

**The relevant implementation was:**

```python
import boto3, os

ssm = boto3.client('ssm')

COMPONENTS = [
    "Reactor Core",
    "Cooling System",
    "Turbine Control",
    "Main Gate",
    "Security Doors",
]

def handler(event, context):
    expected = os.environ['EXPECTED_PASSWORD']
    password = (event or {}).get('password', '')

    if not password or password != expected:
        return {
            "status": "ACCESS DENIED",
            "message": "Invalid or missing access code. PowerPlant systems remain locked.",
            "components": [f"[ ] {c} - LOCKED" for c in COMPONENTS]
        }

    flag = ssm.get_parameter(Name=os.environ['FLAG_PARAM_NAME'])['Parameter']['Value']
    return {
        "status": "ACCESS GRANTED",
        "components": [f"[X] {c} - UNLOCKED" for c in COMPONENTS],
        "flag": flag
    }
```

**The code reveals the following execution logic:**

1. The expected password is retrieved from the Lambda environment variable `EXPECTED_PASSWORD`.
2. The function reads the `password` property from the incoming JSON event.
3. If the supplied password is missing or incorrect, the function returns `ACCESS DENIED`.
4. If the password matches, the function retrieves the flag from **AWS Systems Manager Parameter Store** using the parameter name stored in `FLAG_PARAM_NAME`.
5. It then returns an `ACCESS GRANTED` response and marks all five components as unlocked.

> 💡 This showed exactly which JSON property was required and how the function retrieved the final flag.

---

## 8. Unlocking the Power Plant

I returned to the Lambda test event and replaced the empty JSON object with the access code recovered from the S3 vault:

```json
{
  "password": "TechoWasHere99"
}
```

I saved the event and invoked the function again.

![Lambda test event updated with the recovered access code](lambda_json_change.png)

> ✅ This time, the function successfully validated the password and returned an access-granted response.

![Successful Lambda invocation returning the final flag](lambda_flag_test.png)

**The response confirmed that all five Power Plant components had been unlocked:**

- ⚛️ Reactor Core
- ❄️ Cooling System
- ⚙️ Turbine Control
- 🚪 Main Gate
- 🔒 Security Doors

The function also returned the final challenge flag.

---

## 9. Final Flag

```text
THM{th3_f1n4l_sh0wd0wn}
```

---

## 10. Key Takeaways

This challenge demonstrated several important AWS security concepts:

- 🔍 **IAM enumeration:** identifying users, policies, permissions, and available roles is an important first step when assessing a cloud environment.
- 🔄 **Role assumption:** AWS STS allows authorized identities to assume IAM roles and obtain temporary credentials with the permissions associated with those roles.
- 🎯 **Least privilege:** roles should only have the permissions necessary to perform their intended responsibilities.
- 🪣 **S3 security:** sensitive information such as access codes should not be exposed through improperly restricted storage buckets.
- ⚡ **AWS Lambda:** serverless functions can execute code in response to events and interact with other AWS services.
- 🔐 **AWS Systems Manager Parameter Store:** Lambda can retrieve configuration values and sensitive parameters at runtime, subject to its IAM permissions.

> 💡 **The main lesson:** cloud security depends not only on protecting individual services, but also on controlling how identities, permissions, and resources interact.

### ✅ Challenge completed successfully.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
