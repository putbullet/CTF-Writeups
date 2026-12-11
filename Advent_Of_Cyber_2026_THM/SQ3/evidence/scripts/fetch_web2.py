import urllib.request
import urllib.error
from pathlib import Path

BASE = "http://10.128.153.203:8080"
OUT = Path("evidence/web")

PATHS = [
    "/towncryer/login",
    "/towncryer/register",
    "/towncryer/search",
    "/towncryer/thread/1",
    "/towncryer/thread/2",
    "/towncryer/thread/3",
    "/towncryer/thread/4",
    "/towncryer/thread/5",
    "/towncryer/thread/6",
    "/towncryer/thread/7",
    "/towncryer/thread/8",
    "/towncryer/thread/9",
    "/towncryer/member/CobbleBakes",
    "/towncryer/member/EdnaInk",
    "/towncryer/member/PubKev",
    "/towncryer/member/PennyPinesReads",
    "/towncryer/member/GraniteGus",
    "/towncryer/member/TumbleTom",
    "/towncryer/member/MissAshgrove",
    "/trekkie/athlete/GusGranite",
    "/trekkie/athlete/TomTumble",
    "/trekkie/athlete/ivy_cycles",
    "/trekkie/athlete/martha_walks",
    "/trekkie/athlete/olive_runs",
    "/trekkie/athlete/penny_p",
    "/trekkie/activity/41",
    "/trekkie/activity/42",
    "/trekkie/activity/53",
    "/trekkie/activity/54",
    "/media/avatars/5994016d886f4539b7cd2b885176c95e.png",
    "/admin",
    "/clinic",
    "/dicom",
    "/api",
]

for p in PATHS:
    url = BASE + p
    fname = p.strip("/").replace("/", "_")
    if not fname.endswith(".png"):
        fname += ".html"
    dest = OUT / fname
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = resp.read()
            dest.write_bytes(data)
            print(f"{resp.status} {p} -> {dest} ({len(data)} bytes)")
    except urllib.error.HTTPError as e:
        body = e.read()
        print(f"HTTP {e.code} {p} ({len(body)} bytes)")
        if e.code != 404:
            dest.write_bytes(body)
    except Exception as e:
        print(f"ERR {p}: {e}")
