"""เก็บประกาศลง SQLite และตัดประกาศซ้ำด้วย key = บริษัท + ตำแหน่ง + สถานที่"""
import re
import sqlite3

SCHEMA = """CREATE TABLE IF NOT EXISTS jobs (
    key TEXT PRIMARY KEY,
    company TEXT, title TEXT, location TEXT, url TEXT, source TEXT,
    first_seen TEXT, last_seen TEXT
)"""


def connect(path):
    db = sqlite3.connect(path)
    db.execute(SCHEMA)
    return db


def job_key(job):
    # ตัวเล็ก + ยุบช่องว่าง เพื่อให้ "Data  Intern" กับ "data intern" นับเป็นประกาศเดียวกัน
    return "|".join(re.sub(r"\s+", " ", job[f]).strip().lower() for f in ("company", "title", "location"))


def save(db, jobs, today):
    db.executemany(
        """INSERT INTO jobs VALUES (?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(key) DO UPDATE SET last_seen = excluded.last_seen, url = excluded.url""",
        [(job_key(j), j["company"], j["title"], j["location"], j["url"], j["source"], today, today) for j in jobs],
    )
    db.commit()


def active(db, today):
    """ประกาศที่ยังเห็นอยู่ในรอบล่าสุด (ประกาศที่ปิดไปแล้วจะมี last_seen เก่ากว่า today)"""
    rows = db.execute(
        "SELECT company, title, location, url, first_seen FROM jobs WHERE last_seen = ? ORDER BY company, title", (today,)
    )
    return [dict(zip(("company", "title", "location", "url", "first_seen"), r)) for r in rows]
