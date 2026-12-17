# 🔬 Day 17 – Digital Forensics

**TryHackMe Advent of Cyber 2026**

---

## 📑 Table of Contents

1. [Task 1 – Repairing the Corrupted Image](#task-1--repairing-the-corrupted-image)
2. [Task 2 – Extracting EXIF Metadata](#task-2--extracting-exif-metadata)
3. [Task 3 – Finding Hidden Data](#task-3--finding-hidden-data)
4. [Answers](#answers)
5. [Key Takeaways](#key-takeaways)

---

## Task 1 – Repairing the Corrupted Image

The investigation started with a suspicious file named `grid_dump` on the Desktop.

First, I checked the file type:

```bash
file grid_dump
```

The output identified it as `data`, meaning the system could not recognize its file format.

I then inspected its hexadecimal contents:

```bash
xxd grid_dump | head -5
```

> 🔍 The readable `JFIF` marker indicated that the file was actually a **JPEG image**. However, its first three magic bytes had been overwritten.

The original JPEG signature is:

```text
FF D8 FF
```

I used `hexedit` to replace the first three bytes with the correct values, leaving the fourth byte (`E0`) unchanged.

```bash
hexedit grid_dump
```

After saving the changes, I verified the repaired file:

```bash
file grid_dump
```

> ✅ The system now correctly identified it as a JPEG image.

I opened the image and discovered the first clue:

**Operation Blackout**

![Repaired image showing Operation Blackout](./operation_blackout_image.png)

---

## Task 2 – Extracting EXIF Metadata

JPEG images can contain **EXIF metadata**, including the original capture date, camera information, and GPS coordinates.

I used `exiftool` to inspect the metadata:

```bash
exiftool grid_dump
```

**Relevant fields:**

```text
Date/Time Original : 2026:12:15 03:47:22
GPS Latitude      : 51 deg 30' 26.64" N
GPS Longitude     : 0 deg 7' 40.08" W
```

To convert the GPS coordinates into decimal format, I ran:

```bash
exiftool -c "%.6f" -GPSPosition grid_dump
```

**Output:**

```text
GPS Position : 51.507400 N, 0.127800 W
```

Since the longitude is West, I added a minus sign:

```text
51.507400, -0.127800
```

> 🗺️ I entered these coordinates into Google Maps and identified the location as **London, United Kingdom**.

The original capture date and time was:

```text
2026:12:15 03:47:22
```

---

## Task 3 – Finding Hidden Data

The next step was to investigate whether the JPEG contained additional information or hidden files.

### 1. Searching for Readable Strings

I used `strings` to scan the raw bytes of the image:

```bash
strings grid_dump
```

Among the output, I found the following readable text:

```text
orders.txt
GETBandits note: vault key is bl4ck0ut
```

> 🔑 This revealed a possible hidden archive password: `bl4ck0ut`

### 2. Identifying the Embedded Archive

I used `binwalk` to scan the image for embedded files:

```bash
binwalk grid_dump
```

**Relevant output:**

```text
DECIMAL       HEXADECIMAL     DESCRIPTION
------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01
30            0x1E            TIFF image data, big-endian
600587        0x92A0B          Zip archive data, encrypted at least v2.0 to extract, compressed size: 86, uncompressed size: 75, name: orders.txt
600837        0x92B05          End of Zip archive, footer length: 22
```

> 📦 The output confirmed that an **encrypted ZIP archive** containing `orders.txt` was embedded inside the JPEG image.

![Binwalk command and embedded ZIP archive](./binwalk_command.png)

### 3. Extracting the Hidden Archive

Since the archive was password-protected, I used the password discovered with `strings`:

```bash
unzip -P "bl4ck0ut" grid_dump
```

> ✅ The archive was successfully extracted, producing `orders.txt`.

![Unzip command and extracted archive](./unzip_command.png)

I then read the recovered note:

```bash
cat orders.txt
```

**Output:**

```text
GET Bandits C2 server: 10.10.13.37 | disable grid lockout to restore power
```

> 🚨 This revealed the GET Bandits' command-and-control server and the mechanism that needed to be disabled to restore power.

---

## Answers

| # | Question | Answer |
|---|---|---|
| 1 | Initial file type reported by `file` | `data` |
| 2 | Actual file type | `JPEG` |
| 3 | JPEG magic bytes | `FF D8 FF` |
| 4 | Operation name | `Operation Blackout` |
| 5 | Original date and time | `2026:12:15 03:47:22` |
| 6 | GPS location | `London` |
| 7 | Hidden archive password | `bl4ck0ut` |
| 8 | Hidden file type | `ZIP archive` |
| 9 | GET Bandits' C2 server IP | `10.10.13.37` |
| 10 | What must be disabled to restore power? | `grid lockout` |

---

## Key Takeaways

- 🔏 **Magic bytes:** file signatures help identify file formats even when extensions are missing or corrupted.
- 🛠️ **Hex editing:** `hexedit` can repair corrupted file headers by modifying individual bytes.
- 📍 **EXIF metadata:** photographs can reveal capture timestamps and GPS coordinates.
- 🔤 **Strings:** readable text embedded in binary files can expose passwords and hidden clues.
- 📦 **Binwalk:** detects files embedded inside other files by identifying their signatures.
- 🔓 **Unzip:** can extract password-protected ZIP archives using the correct password.

> 💡 This investigation demonstrated how a seemingly ordinary JPEG image can contain metadata, hidden files, and sensitive operational information.

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
