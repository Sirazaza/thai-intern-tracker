"""เขียนตารางประกาศฝึกงานลง README ระหว่าง marker สองตัว (ส่วนอื่นของ README ไม่แตะ)"""
import re

START, END = "<!-- jobs:start -->", "<!-- jobs:end -->"
INTERN = re.compile(r"\bintern(ship)?s?\b|\btrainee\b|\bco-?op\b|cooperative|ฝึกงาน|สหกิจ", re.I)


def is_intern(title):
    return bool(INTERN.search(title))


def table(jobs, n_companies, today):
    interns = [j for j in jobs if is_intern(j["title"])]
    lines = [
        f"อัปเดต {today} · ติดตาม {n_companies} บริษัท · ประกาศในไทย {len(jobs)} ตำแหน่ง · ฝึกงาน {len(interns)} ตำแหน่ง",
        "",
        "| บริษัท | ตำแหน่ง | สถานที่ | เจอครั้งแรก |",
        "|---|---|---|---|",
    ]
    for j in interns:
        title = j["title"].replace("|", "/")
        lines.append(f'| {j["company"]} | [{title}]({j["url"]}) | {j["location"].replace("|", "/")} | {j["first_seen"]} |')
    return "\n".join(lines)


def update_readme(path, jobs, n_companies, today):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    before, rest = text.split(START, 1)
    after = rest.split(END, 1)[1]
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{before}{START}\n{table(jobs, n_companies, today)}\n{END}{after}")
