# SQ3 – Doctors Orders: Investigation Log

## Directory Layout
- [answers.md](file:///mnt/g/code/CTF-Writeups/Advent_Of_Cyber_2026_THM/SQ3/answers.md): Final challenge answer status and blockers.
- [SSH_Success.png](file:///mnt/g/code/CTF-Writeups/Advent_Of_Cyber_2026_THM/SQ3/SSH_Success.png): Pre-existing screenshot of SSH access to AttackBox `10.128.173.167`.
- `evidence/web/`: Saved HTTP responses and avatar PNGs collected from `http://10.128.153.203:8080`.
- `evidence/scripts/`: Python collection and verification scripts used during the investigation.

## Verified Findings Summary

### 1. Web Application Surface (`10.128.153.203:8080`)
- Server header observed: `gunicorn`.
- `/robots.txt`, `/sitemap.xml`, `/admin`, `/clinic`, `/dicom`, `/api`, `/favicon.ico`, `/static/`, `/media/`, `/games/` all returned HTTP `404` (207 bytes).
- **Trekkie (`/trekkie/`)**:
  - 11 registered athletes on `/trekkie/athletes`: `DocWill`, `dot_rides`, `GusGranite`, `ivy_cycles`, `martha_walks`, `olive_runs`, `penny_p`, `philwall`, `RidgeRunner_84`, `SheriffH`, `TomTumble`.
  - `/trekkie/map` embeds `var ACTS` containing 52 activities (`id` `1` through `52`); `/trekkie/activity/53` and `/trekkie/activity/54` returned HTTP `404`.
  - `DocWill` is **Will Wellby** (`"Town GP. Do as I say, not as I do."`, member since August 2023), with two lunchtime runs (`41`, `42`) near Lake Lockbox.
  - `ivy_cycles` is **Ivy Sterling** (`"Cycling commuter. Rain or shine."`), with six morning commutes (`43`–`48`, 21–30 Oct 2026 between `07:05` and `07:49`) ending at `[750, 185]`, inside the Medical Centre footprint (`x=700..800, y=130..185`).
  - `RidgeRunner_84` activities (`49`–`52`) include text noting late-night observations outside the clinic (`"Lights still on at the clinic at this hour. Interesting."`, `"You see things if you stand still long enough."`).
- **Town Cryer (`/towncryer/`)**:
  - 7 forums, 8 threads (`/towncryer/thread/1` through `/towncryer/thread/8`), 32 total posts, 12 members.
  - `/towncryer/thread/9` returned HTTP `404`.
  - Threads state `"Replies are disabled on this board while it's in read-only archive mode"`, and `/towncryer/register` states registration is closed.
  - `RidgeRunner_84` uses identical 256×256 RGBA PNG avatars on Trekkie and Town Cryer (`SHA-256: 1abd6ff934111358d20f491de6394fc16387146277cb0e3a5ec4e8756819bcc8`, containing only `IHDR` and `IEND` chunks).
- **PeakBook (`/peakbook/`)**:
  - `/peakbook/messages` redirects to `/peakbook/?next=/peakbook/messages`, indicating a protected messaging route.
  - `/peakbook/about`, `/peakbook/privacy`, `/peakbook/terms`, `/peakbook/login`, `/peakbook/feed`, `/peakbook/home`, `/peakbook/profile`, `/peakbook/u/RidgeRunner_84`, `/peakbook/user/RidgeRunner_84` returned HTTP `404`.
- **Arcade Games (`/games/one-eyed-hacks`, `/games/ransommit-run`)**:
  - Self-contained HTML5 canvas games using `localStorage` only; `One Eyed Hacks` includes a `COMMUNITY_HANDLES` array containing `"kev.malone"`.
- **Handle Hunter (`/handlehunter`)**:
  - Confirmed `Trekkie` profiles for `DocWill` and `ivy_cycles`, `Town Cryer` profiles for `DotMatrix`, `F1r3wall_Phil`, and `Sheriff_Hashley`, and `not found` for `BanditYeti`, `kev.malone`, `will`, and `ivy`.

### 2. Targeted Credential Verification Attempts
- Tested `RidgeRunner_84` with `cherrypie` + years `1970..2026` and capitalization/punctuation variants (`CherryPie1984`, `Cherrypie1984`, `cherrypie84`, `cherrypie!`, `cherrypie1984!`, `cherry_pie1984`, `cherry1984`, `cabindog1984`) against `/trekkie/login`, `/peakbook/`, and `/towncryer/login`; none succeeded.

### 3. DICOM Service Probing (`10.128.153.203:11112`)
- Sent PS3.8 `A-ASSOCIATE-RQ` PDUs for 34 OSINT-derived AE titles (`ANY-SCP`, `CYPHERCREEK`, `CYPHER_CREEK`, `CYPHER-CREEK`, `CYPHERCLINIC`, `CYPHER_CLINIC`, `CYPHER-CLINIC`, `CCCLINIC`, `CC_CLINIC`, `CC-CLINIC`, `CCMEDICAL`, `CC_MEDICAL`, `CYPHERMED`, `CYPHER_MED`, `MEDCENTRE`, `MEDCENTER`, `MEDICALCENTRE`, `MEDICAL_CENTRE`, `MEDICAL_CENTER`, `DOCWILL`, `DOC_WILL`, `DRWILL`, `DR_WILL`, `DRWELLBY`, `WELLBY`, `WILLWELLBY`, `PACS`, `DICOM`, `CLINICPACS`, `CLINIC_PACS`, `CLINIC-PACS`, `RADIOLOGY`, `XRAY`, `DOCTORSORDERS`).
- All 34 returned `A-ASSOCIATE-RJ` (`result=1`, `source=1`, `reason=7`, called AE title not recognized).
