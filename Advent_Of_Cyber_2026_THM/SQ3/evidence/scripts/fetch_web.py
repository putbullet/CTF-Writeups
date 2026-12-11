import os
import urllib.request
import urllib.error
from pathlib import Path

BASE = "http://10.128.153.203:8080"
OUT = Path("evidence/web")
OUT.mkdir(parents=True, exist_ok=True)

PATHS = [
    "/",
    "/robots.txt",
    "/sitemap.xml",
    "/trekkie/athletes",
    "/trekkie/login",
    "/trekkie/map",
    "/trekkie/athlete/RidgeRunner_84",
    "/trekkie/athlete/DocWill",
    "/trekkie/athlete/SheriffH",
    "/trekkie/athlete/philwall",
    "/trekkie/athlete/dot_rides",
    "/trekkie/activity/49",
    "/trekkie/activity/50",
    "/trekkie/activity/51",
    "/trekkie/activity/52",
    "/games/one-eyed-hacks",
    "/games/ransommit-run",
    "/towncryer/",
    "/towncryer/members",
    "/towncryer/member/RidgeRunner_84",
    "/towncryer/member/F1r3wall_Phil",
    "/towncryer/member/DotMatrix",
    "/towncryer/member/Sheriff_Hashley",
    "/towncryer/member/admin",
    "/peakbook/",
    "/guestbook",
    "/gazette",
    "/library",
    "/handlehunter",
    "/weather",
    "/media/avatars/efaeee193e424eebbaa2029d093f9209.png",
]

for p in PATHS:
    url = BASE + p
    fname = p.strip("/").replace("/", "_") or "index"
    if not fname.endswith(".png") and not fname.endswith(".txt") and not fname.endswith(".xml"):
        fname += ".html"
    dest = OUT / fname
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
            headers = dict(resp.headers)
            dest.write_bytes(data)
            print(f"{resp.status} {p} -> {dest} ({len(data)} bytes) Server={headers.get('Server')} Set-Cookie={headers.get('Set-Cookie')}")
    except urllib.error.HTTPError as e:
        body = e.read()
        dest.write_bytes(body)
        print(f"HTTP {e.code} {p} -> {dest} ({len(body)} bytes)")
    except Exception as e:
        print(f"ERR {p}: {e}")
