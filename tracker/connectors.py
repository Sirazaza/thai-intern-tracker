"""Connector ต่อ ATS หนึ่งเจ้า: รับ (client, slug) คืน list ของ dict {title, location, url}

ทุก connector คืนรูปแบบเดียวกัน ส่วนการกรองเฉพาะประกาศในไทยทำทีเดียวใน is_thai()
"""
import re

THAI_PLACES = (
    "thailand", "bangkok", "ประเทศไทย", "กรุงเทพ", "nonthaburi", "pathum thani", "samut prakan",
    "chonburi", "chon buri", "rayong", "chachoengsao", "ayutthaya", "chiang mai", "phuket", "khon kaen",
)


def is_thai(location: str) -> bool:
    loc = (location or "").lower()
    return any(p in loc for p in THAI_PLACES)


def greenhouse(client, slug):
    jobs = client.get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs").json()["jobs"]
    return [{"title": j["title"], "location": j["location"]["name"], "url": j["absolute_url"]} for j in jobs]


def lever(client, slug):
    jobs = client.get(f"https://api.lever.co/v0/postings/{slug}?mode=json").json()
    return [{
        "title": j["text"],
        "location": "; ".join([j["categories"].get("location") or ""] + (j["categories"].get("allLocations") or [])),
        "url": j["hostedUrl"],
    } for j in jobs]


def ashby(client, slug):
    jobs = client.get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}").json()["jobs"]
    return [{
        "title": j["title"],
        "location": "; ".join([j.get("location") or ""] + [s.get("location") or "" for s in j.get("secondaryLocations", [])]),
        "url": j["jobUrl"],
    } for j in jobs]


def smartrecruiters(client, slug):
    out, offset = [], 0
    while True:  # API ให้ครั้งละไม่เกิน 100 ต้องวนหน้า
        page = client.get(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings",
                          params={"country": "th", "limit": 100, "offset": offset}).json()
        for j in page["content"]:
            out.append({
                "title": j["name"],
                "location": f'{j["location"].get("city") or ""}, Thailand',  # กรอง country=th ที่ฝั่ง API แล้ว
                "url": f"https://jobs.smartrecruiters.com/{slug}/{j['id']}",
            })
        offset += 100
        if offset >= page["totalFound"]:
            return out


def workable(client, slug):
    out, body = [], {}
    while True:
        page = client.post(f"https://apply.workable.com/api/v3/accounts/{slug}/jobs", json=body).json()
        for j in page["results"]:
            loc = j.get("location") or {}
            out.append({
                "title": j["title"],
                "location": f'{loc.get("city") or ""}, {loc.get("country") or ""}',
                "url": f"https://apply.workable.com/{slug}/j/{j['shortcode']}/",
            })
        if not page.get("nextPage"):
            return out
        body = {"token": page["nextPage"]}


def breezy(client, slug):
    jobs = client.get(f"https://{slug}.breezy.hr/json").json()
    return [{
        "title": j["name"],
        "location": f'{j["location"].get("city") or ""}, {(j["location"].get("country") or {}).get("name") or ""}',
        "url": j["url"],
    } for j in jobs]


def bamboohr(client, slug):
    jobs = client.get(f"https://{slug}.bamboohr.com/careers/list").json()["result"]
    return [{
        "title": j["jobOpeningName"].strip(),
        "location": f'{j["location"].get("city") or ""}, {j["location"].get("state") or ""}',
        "url": f"https://{slug}.bamboohr.com/careers/{j['id']}",
    } for j in jobs]


def workday(client, slug):
    """slug = 'pwc.wd3' อ่านจาก sitemap ที่ประกาศไว้ใน robots.txt (ไม่ใช้ JSON ภายในของ Workday)"""
    robots = client.get(f"https://{slug}.myworkdayjobs.com/robots.txt").text
    out = []
    for sitemap in re.findall(r"Sitemap:\s*(\S+)", robots):
        for url in re.findall(r"<loc>([^<]+)</loc>", client.get(sitemap).text):
            # .../job/<location>/<Title-Words>_<reqId>  (บาง URL ไม่มีส่วน location)
            parts = url.split("/job/", 1)[-1].split("/")
            out.append({
                "title": parts[-1].rsplit("_", 1)[0].replace("-", " ").strip(),
                "location": parts[0].replace("-", " ") if len(parts) > 1 else "",
                "url": url,
            })
    return out


CONNECTORS = {f.__name__: f for f in (greenhouse, lever, ashby, smartrecruiters, workable, breezy, bamboohr, workday)}
