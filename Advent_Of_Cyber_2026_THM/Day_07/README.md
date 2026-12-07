# 🌐 Day 07 – How Websites Really Work

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Difficulty** | 🟢 Easy |
| **Author** | Soulaimane (putbullet) |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Learning Objectives](#learning-objectives)
3. [Task 1 – The Bait Behind the Holidays](#task-1--the-bait-behind-the-holidays)
4. [Task 2 – Meet the GET Bandits](#task-2--meet-the-get-bandits)
5. [Task 3 – Inspecting the HTTP Request](#task-3--inspecting-the-http-request)
6. [Final Answers](#final-answers)
7. [Key Takeaways](#key-takeaways)

---

## Introduction

On Day 7 of Advent of Cyber 2026, McSkidy investigates the suspicious website linked in the phishing email that convinced Wareville's residents to leave town for a fully paid December holiday.

The suspicious URL was:

```text
https://tbfc-holiday-2026.thm/confirm
```

> 🎯 **Objective:** understand how websites work, inspect the structure and source code of a phishing page, and examine the HTTP communication between a browser and a web server.

This investigation also introduces the **GET Bandits**, Echo and Techno, who are suspected of being behind the phishing campaign.

---

## Learning Objectives

- [x] Understand the building blocks of web pages: HTML, CSS, and JavaScript.
- [x] Learn how DNS translates domain names into IP addresses.
- [x] Understand how browsers communicate with web servers using HTTP and HTTPS.
- [x] Explore HTTP methods, request headers, and response status codes.
- [x] Investigate the suspicious holiday gift portal.

---

## Task 1 – The Bait Behind the Holidays

The phishing email promised employees a fully paid December holiday and directed them to a fake gift portal.

The website requested information that could help attackers prepare a larger operation against Wareville and the TBFC infrastructure.

**Requested information:**

- 🧑 Full name
- 🏢 Department or team
- 💻 Systems and applications used daily
- 🔑 Current system password
- 🛡️ Security tools used by the team

> 🚨 The most suspicious part was the request for the employee's **current system password** under the pretext of account verification.

### Inspecting the Website

The simulated browser provided three tabs:

| Tab | Purpose |
|---|---|
| 🖼️ **The Site** | Displays the website as visitors would see it |
| 📝 **The Code** | Shows the source code used by the browser to build the page |
| 📡 **The Request** | Displays the HTTP request and response details |

![TBFC Holiday Gift Portal](01-holiday-gift-portal.png)

> 📸 **Screenshot 1 – The phishing website:** the page impersonates a legitimate holiday gift portal. Its form collects personal and organizational information, including the victim's current password.

### Understanding HTML

**HTML** stands for **HyperText Markup Language**. It defines the structure and content of a web page using tags. Examples include:

- `<h1>` for a main heading
- `<p>` for a paragraph
- `<img>` for an image
- `<button>` for a button
- `<form>` for a form

A basic HTML document contains:

| Element | Purpose |
|---|---|
| `<html>` | The root element of the page |
| `<head>` | Contains metadata, styles, and other page information |
| `<body>` | Contains the content displayed in the browser |

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <title>AoC Website</title>
</head>
<body>
    <h2>Welcome to Wareville!</h2>
    <p>This is a simple web page.</p>
</body>
</html>
```

### Understanding CSS

**CSS** stands for **Cascading Style Sheets**. It controls the presentation of HTML elements, including:

- 🎨 Colors
- 🔤 Fonts
- 🖼️ Backgrounds
- 📐 Sizes
- ↔️ Alignment
- 📊 Layout

CSS rules can be included inside a `<style>` tag or loaded from an external stylesheet.

```css
body {
    background-color: #f0f4f8;
    text-align: center;
    font-family: Arial, sans-serif;
}

h2 {
    color: red;
}
```

> 💡 The `background-color` property defines the background color of the page. Colors can be represented using hexadecimal values such as `#f0f4f8`.

![Holiday Gift Portal source code](02-holiday-gift-portal-source-code.png)

> 📸 **Screenshot 2 – Website source code:** the Code tab exposes the HTML and CSS behind the phishing page. Inspecting the source helps identify how the visible page is structured and styled.

### Understanding JavaScript

**JavaScript** is a programming language used to add behavior and interactivity to websites. It can be used for:

- 🎞️ Animations
- ✅ Form validation
- 🔔 Pop-ups and notifications
- 🖱️ Interactive elements
- 🔄 Dynamic content updates

> HTML defines the **structure**, CSS controls the **appearance**, and JavaScript adds **interactivity**.

### ✅ Task 1 – Answers

| # | Question | Answer |
|---|---|---|
| 1 | What language defines the structure of web pages and uses tags like `<p>`? | `HTML` |
| 2 | What is the hexadecimal background color shown in the website's source code? | `[INSERT THE VALUE FROM THE CODE TAB]` |
| 3 | What language can be used for web page animation and interactivity? | `JavaScript` |

---

## Task 2 – Meet the GET Bandits

The next part of the investigation introduces the **GET Bandits**, Echo and Techno — suspected of being responsible for the phishing email and the malicious website.

To understand how the website communicates with visitors, the room explains how the World Wide Web works.

### DNS – Domain Name System

Before a browser can connect to a website, it needs to determine the server's IP address.

**DNS** stands for **Domain Name System**. It translates human-readable domain names into IP addresses.

| | |
|---|---|
| **Domain** | `tbfc-holiday-2026.thm` |
| **IP** | `10.10.87.42` |

**Simplified DNS resolution process:**

1. The browser requests the IP address associated with a domain.
2. A DNS resolver looks up the domain.
3. The resolver returns the corresponding IP address.
4. The browser connects to the server using that IP address.

### HTTP – Hypertext Transfer Protocol

**HTTP** stands for **Hypertext Transfer Protocol**. It defines how a browser and a web server exchange requests and responses.

**When a user visits a website:**

1. The browser resolves the domain through DNS.
2. It connects to the server's IP address.
3. It requests the required resource.
4. The server processes the request.
5. The server returns a response containing the requested content and a status code.

### HTTP vs HTTPS

**HTTPS** is the secure version of HTTP. Both protocols follow the same general request-and-response process, but HTTPS **encrypts** communication between the browser and the server using TLS.

> 🔒 This protects transmitted information against unauthorized interception and modification while in transit.

### Common HTTP Methods

HTTP methods describe the action a client wants the server to perform.

| Method | Purpose |
|---|---|
| **GET** | Retrieves a resource, such as a web page |
| **POST** | Sends data to the server, commonly through a form |
| **DELETE** | Requests deletion of a resource |

**In the phishing scenario:**

- Opening the holiday portal causes the browser to send a **GET** request.
- Submitting the gift form causes the browser to send a **POST** request containing the submitted information.

> ⚠️ This is important because the attackers designed the page to collect sensitive information from employees.

### HTTP Headers

HTTP headers provide additional information about a request or response.

| Header | Purpose |
|---|---|
| `Host` | Specifies the target host |
| `Accept` | Indicates the content types the client can accept |
| `User-Agent` | Identifies the client software |

### HTTP Response Status Codes

The server returns a status code to indicate the result of the request.

| Status Code | Meaning |
|---|---|
| 200 | ✅ OK – The request succeeded |
| 301 | ↪️ Moved Permanently – The resource has a new permanent URL |
| 302 | ↪️ Found – Temporary redirection |
| 403 | 🚫 Forbidden – The server refuses access |
| 404 | ❓ Not Found – The requested resource could not be found |
| 500 | 💥 Internal Server Error – The server encountered an error |

---

## Task 3 – Inspecting the HTTP Request

The final investigation step was to open the **The Request** tab in the simulated browser.

This tab displays the HTTP communication generated when accessing the phishing website.

![HTTP request and response details](03-http-request-details.png)

> 📸 **Screenshot 3 – HTTP request details:** the request information revealed the IP address of the malicious domain, the browser's User-Agent header, and the response status returned by the server.

### Investigation Results

| # | Finding | Value |
|---|---|---|
| 1 | Malicious domain IP address | `10.10.87.42` |
| 2 | User-Agent header | `Mozilla/5.0` |
| 3 | HTTP response status | `200` |

> ✅ The status code `200` means the request was successfully processed.

### ✅ Task 3 – Answers

| # | Question | Answer |
|---|---|---|
| 1 | What is the IP address of the malicious domain? | `10.10.87.42` |
| 2 | What User-Agent header did the browser provide? | `Mozilla/5.0` |
| 3 | What status code did the web server return? | `200` |

---

## Final Answers

| Question | Answer |
|---|---|
| Language defining web page structure | `HTML` |
| Website background color | `[INSERT THE VALUE FROM THE CODE TAB]` |
| Language for animations and interactivity | `JavaScript` |
| Malicious domain IP address | `10.10.87.42` |
| User-Agent | `Mozilla/5.0` |
| HTTP response status code | `200` |

---

## Key Takeaways

Day 7 introduced the fundamentals of how websites work and how browsers communicate with web servers.

**Main concepts covered:**

- **HTML** defines the structure of a web page.
- **CSS** controls the appearance and styling of a page.
- **JavaScript** adds interactivity and dynamic behavior.
- **DNS** translates domain names into IP addresses.
- **HTTP** defines the communication between browsers and web servers.
- **GET** requests retrieve resources, while **POST** requests commonly submit data.
- **HTTP headers** provide additional information about requests and responses.
- **HTTP status codes** indicate the result of a server request.

> 💡 The phishing website demonstrated how attackers can create convincing pages to collect sensitive information. A website may look legitimate, but inspecting its source code, URL, and HTTP behavior can reveal important clues about its purpose.

### ✅ Day 7 completed.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
