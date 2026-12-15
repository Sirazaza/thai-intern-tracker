"""test ไม่ยิงเน็ตจริง: ใช้ httpx.MockTransport ส่งข้อมูลปลอมรูปแบบเดียวกับ API จริงกลับไป"""
import httpx
import pytest

from tracker import connectors, render, store

FAKE = {
    "boards-api.greenhouse.io": {"jobs": [{"title": "Data Intern", "location": {"name": "Bangkok"}, "absolute_url": "https://gh/1"}]},
    "api.lever.co": [{"text": "DevOps Intern", "categories": {"location": "Bangkok, Thailand", "allLocations": []}, "hostedUrl": "https://lv/1"}],
    "api.ashbyhq.com": {"jobs": [{"title": "SRE", "location": "Singapore", "secondaryLocations": [{"location": "Bangkok"}], "jobUrl": "https://ab/1"}]},
    "api.smartrecruiters.com": {"totalFound": 1, "content": [{"id": "9", "name": "Intern", "location": {"city": "Rayong"}}]},
    "apply.workable.com": {"results": [{"title": "Backend", "shortcode": "AB1", "location": {"city": "Bangkok", "country": "Thailand"}}]},
    "x.breezy.hr": [{"name": "QA Intern", "url": "https://bz/1", "location": {"city": "Bangkok", "country": {"name": "Thailand"}}}],
    "x.bamboohr.com": {"result": [{"id": "5", "jobOpeningName": " Dev ", "location": {"city": "Pathum Wan", "state": "Bangkok"}}]},
}
WORKDAY_ROBOTS = "User-agent: *\nSitemap: https://x.wd3.myworkdayjobs.com/Careers/siteMap.xml\n"
WORKDAY_SITEMAP = "<urlset><url><loc>https://x.wd3.myworkdayjobs.com/Careers/job/Bangkok/Data-Engineer-Intern_R123</loc></url></urlset>"


def handler(request):
    host = request.url.host
    if host.endswith("myworkdayjobs.com"):
        return httpx.Response(200, text=WORKDAY_ROBOTS if request.url.path == "/robots.txt" else WORKDAY_SITEMAP)
    return httpx.Response(200, json=FAKE[host])


@pytest.fixture
def client():
    return httpx.Client(transport=httpx.MockTransport(handler))


@pytest.mark.parametrize("name,slug,expected", [
    ("greenhouse", "x", {"title": "Data Intern", "location": "Bangkok", "url": "https://gh/1"}),
    ("lever", "x", {"title": "DevOps Intern", "location": "Bangkok, Thailand", "url": "https://lv/1"}),
    ("ashby", "x", {"title": "SRE", "location": "Singapore; Bangkok", "url": "https://ab/1"}),
    ("smartrecruiters", "x", {"title": "Intern", "location": "Rayong, Thailand", "url": "https://jobs.smartrecruiters.com/x/9"}),
    ("workable", "x", {"title": "Backend", "location": "Bangkok, Thailand", "url": "https://apply.workable.com/x/j/AB1/"}),
    ("breezy", "x", {"title": "QA Intern", "location": "Bangkok, Thailand", "url": "https://bz/1"}),
    ("bamboohr", "x", {"title": "Dev", "location": "Pathum Wan, Bangkok", "url": "https://x.bamboohr.com/careers/5"}),
    ("workday", "x.wd3", {"title": "Data Engineer Intern", "location": "Bangkok",
                          "url": "https://x.wd3.myworkdayjobs.com/Careers/job/Bangkok/Data-Engineer-Intern_R123"}),
])
def test_connector_normalizes(client, name, slug, expected):
    jobs = connectors.CONNECTORS[name](client, slug)
    assert jobs == [expected]
    assert connectors.is_thai(jobs[0]["location"])


def test_is_thai():
    assert connectors.is_thai("Amata City Rayong Industrial Estate")
    assert not connectors.is_thai("Singapore")
    assert not connectors.is_thai("")


def test_is_intern():
    assert render.is_intern("[Summer Internship 2027] Back-end Internship BKK")
    assert render.is_intern("นักศึกษาฝึกงาน Data")
    assert not render.is_intern("International Sales Manager")  # มีคำว่า intern อยู่ในคำ แต่ไม่ใช่ฝึกงาน


def test_duplicates_are_merged():
    db = store.connect(":memory:")
    job = {"company": "Binance", "title": "Data  Intern", "location": "Bangkok", "url": "u1", "source": "greenhouse"}
    store.save(db, [job, dict(job, title="data intern", url="u2", source="lever")], "2026-12-15")
    store.save(db, [job], "2026-12-16")
    rows = store.active(db, "2026-12-16")
    assert len(rows) == 1 and rows[0]["first_seen"] == "2026-12-15"


def test_readme_only_replaces_between_markers(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text(f"intro\n{render.START}\nold\n{render.END}\nfooter\n", encoding="utf-8")
    jobs = [{"company": "A", "title": "Dev Intern | BKK", "location": "Bangkok", "url": "u", "first_seen": "d"},
            {"company": "A", "title": "Senior Dev", "location": "Bangkok", "url": "u", "first_seen": "d"}]
    render.update_readme(readme, jobs, 1, "2026-12-15")
    text = readme.read_text(encoding="utf-8")
    assert text.startswith("intro\n") and text.endswith("footer\n") and "old" not in text
    assert "Dev Intern / BKK" in text and "Senior Dev" not in text
