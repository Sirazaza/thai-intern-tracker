"""รันทั้งหมดด้วยคำสั่งเดียว: python -m tracker"""
import csv
import datetime
import time

import httpx

from . import render, store
from .connectors import CONNECTORS, is_thai

USER_AGENT = "thai-intern-tracker/0.1 (student project; daily, 1 request/sec)"


def run(companies_csv="companies.csv", db_path="jobs.db", readme="README.md"):
    today = datetime.date.today().isoformat()
    with open(companies_csv, encoding="utf-8") as f:
        companies = list(csv.DictReader(f))
    db = store.connect(db_path)
    failed = []
    hooks = {"response": [lambda r: r.raise_for_status()]}  # 404/429 กลายเป็น error แทนที่จะได้ข้อมูลเพี้ยน
    with httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=30, follow_redirects=True, event_hooks=hooks) as client:
        for c in companies:
            try:
                jobs = CONNECTORS[c["ats"]](client, c["slug"])
            except Exception as e:  # แหล่งเดียวพังต้องไม่ทำให้ทั้งรอบล้ม
                failed.append(f'{c["name"]} ({c["ats"]}/{c["slug"]}): {type(e).__name__} {e}'[:160])
                continue
            thai = [dict(j, company=c["name"], source=c["ats"]) for j in jobs if is_thai(j["location"])]
            store.save(db, thai, today)
            print(f'{c["name"]:<28} {c["ats"]:<16} ในไทย {len(thai):>4} / ทั้งหมด {len(jobs)}')
            time.sleep(1)  # ดึงแบบสุภาพ
    jobs = store.active(db, today)
    render.update_readme(readme, jobs, len(companies), today)
    print(f"\nสำเร็จ {len(companies) - len(failed)}/{len(companies)} บริษัท, ประกาศในไทย {len(jobs)}")
    for f in failed:
        print("  พัง:", f)


if __name__ == "__main__":
    run()
