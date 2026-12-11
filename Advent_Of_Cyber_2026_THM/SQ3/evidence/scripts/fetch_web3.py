import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path

BASE = "http://10.128.153.203:8080"
OUT = Path("evidence/web")

PATHS = [
    "/trekkie/activity/43",
    "/trekkie/activity/44",
    "/trekkie/activity/45",
    "/trekkie/activity/46",
    "/trekkie/activity/47",
    "/trekkie/activity/48",
    "/trekkie/activity/38",
    "/trekkie/activity/24",
    "/trekkie/activity/30",
    "/handlehunter?handle=RidgeRunner_84",
    "/handlehunter?handle=DocWill",
    "/handlehunter?handle=ivy_cycles",
    "/handlehunter?handle=DotMatrix",
    "/handlehunter?handle=F1r3wall_Phil",
    "/handlehunter?handle=Sheriff_Hashley",
    "/handlehunter?handle=kev.malone",
    "/handlehunter?handle=BanditYeti",
    "/handlehunter?handle=will",
    "/handlehunter?handle=ivy",
]

for p in PATHS:
    url = BASE + p
    fname = p.strip("/").replace("/", "_").replace("?", "_").replace("=", "_") + ".html"
    dest = OUT / fname
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
            dest.write_bytes(data)
            print(f"{resp.status} {p} -> {len(data)} bytes")
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {p}")
    except Exception as e:
        print(f"ERR {p}: {e}")
