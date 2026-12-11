import http.cookiejar
import urllib.request
import urllib.parse
import urllib.error

BASE = "http://10.128.153.203:8080"

def fetch(path, method="GET", data=None):
    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    enc = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(BASE + path, data=enc, method=method, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with opener.open(req, timeout=8) as r:
            body = r.read().decode("utf-8", "replace")
            print(f"{method} {path} -> {r.status} {r.geturl()} headers={dict(r.headers)} cookies={[(c.name,c.value) for c in cj]}")
            return body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"{method} {path} -> HTTP {e.code} headers={dict(e.headers)}")
        return body

b1 = fetch("/trekkie/login", "POST", {"username": "notareal", "password": "bad"})
print("trekkie/login POST snippet:", b1[b1.find("<form")-200:b1.find("</form>")+100])

b2 = fetch("/towncryer/search?q=cherry")
print("towncryer search cherry len:", len(b2), "found cherry?", "cherry" in b2.lower())

b3 = fetch("/towncryer/search?q=clinic")
print("towncryer search clinic len:", len(b3))

for p in [
    "/peakbook/about",
    "/peakbook/privacy",
    "/peakbook/terms",
    "/peakbook/login",
    "/peakbook/feed",
    "/peakbook/home",
    "/peakbook/messages",
    "/peakbook/profile",
    "/peakbook/u/RidgeRunner_84",
    "/peakbook/user/RidgeRunner_84",
    "/favicon.ico",
    "/static/",
    "/media/",
    "/games/",
    "/nonexistent_404_check",
    "/trekkie/activity/999999",
]:
    fetch(p)
