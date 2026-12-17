# แหล่งข้อมูล (ขั้น 0: เช็คความเป็นไปได้)

เช็คเมื่อ 2026-12-15 โดยยิง API จริงทีละบริษัท (User-Agent: `thai-intern-tracker-research/0.1`, หน่วง 0.4–0.5 วินาทีต่อ request)
และอ่าน `robots.txt` ของแต่ละโฮสต์

**ผล: ดึงอัตโนมัติผ่าน ATS ได้ 10/20 บริษัท → ผ่านเกณฑ์ (≥ 8) ไปขั้น 1 ได้**
(ถ้านับเฉพาะ API ที่มีเอกสารทางการ จะได้ 7 ดูหมายเหตุด้านล่าง)

## ตาราง

| # | บริษัท | ระบบ (ATS) | Endpoint ที่ใช้ | ประกาศในไทย ณ วันเช็ค | robots.txt | ดึงอัตโนมัติได้? |
|---|---|---|---|---|---|---|
| 1 | Agoda | Greenhouse | `boards-api.greenhouse.io/v1/boards/agoda/jobs` | 212 (มี Data Platform Intern, DevOps) | อนุญาต | ✅ API ทางการ |
| 2 | Sertis | Greenhouse | `boards-api.greenhouse.io/v1/boards/sertis/jobs` | 7 (มี Data Scientist Intern, SWE Intern) | อนุญาต | ✅ API ทางการ |
| 3 | Gulf Binance | Greenhouse (board ของ Binance) | `boards-api.greenhouse.io/v1/boards/binance/jobs` + กรอง location ไทย | 7 | อนุญาต | ✅ API ทางการ |
| 4 | Lalamove | Lever | `api.lever.co/v0/postings/lalamove?mode=json` | 7 | อนุญาต | ✅ API ทางการ |
| 5 | Ninja Van | Lever | `api.lever.co/v0/postings/ninjavan?mode=json` | 4 | อนุญาต | ✅ API ทางการ |
| 6 | Grab | SmartRecruiters | `api.smartrecruiters.com/v1/companies/grab/postings` | 3 (ใน 100 อันแรก ต้องทำ pagination) | ไม่มีไฟล์ | ✅ API ทางการ |
| 7 | Wisesight | SmartRecruiters | `api.smartrecruiters.com/v1/companies/wisesight/postings` | 1 | ไม่มีไฟล์ | ✅ API ทางการ |
| 8 | SCB TechX | Breezy HR | `scb-techx-co-ltd.breezy.hr/json` | 8 | อนุญาต | ⚠️ endpoint สาธารณะ แต่ไม่พบเอกสารทางการ |
| 9 | Datawow | Workable | `POST apply.workable.com/api/v3/accounts/datawow/jobs` | 9 | อนุญาต | ⚠️ endpoint สาธารณะ แต่ไม่พบเอกสารทางการ |
| 10 | Finnomena | BambooHR | `finnomena.bamboohr.com/careers/list` | 15 (มี Strategy Intern) | อนุญาต | ⚠️ endpoint สาธารณะ แต่ไม่พบเอกสารทางการ |
| 11 | LINE MAN Wongnai | หน้าเว็บของบริษัทเอง | `careers.lmwn.com` (ประกาศอยู่ใน HTML) | มี | อนุญาตทั้งหมด | 🟡 ได้ ถ้าเขียน parser HTML (ยังไม่ได้อ่าน ToS) |
| 12 | KBTG | หน้าเว็บของบริษัทเอง | `kbtg.tech/en/careers` | ไม่ได้นับ | อนุญาต | 🟡 ต้องดูว่าประกาศโหลดด้วย JS ไหม |
| 13 | SCB 10X | หน้าเว็บของบริษัทเอง | `scb10x.com/careers` | ไม่ได้นับ | อนุญาต | 🟡 เหมือนข้อ 12 |
| 14 | True Digital Group | หน้าเว็บของบริษัทเอง (WordPress) | `truedigital.com/career` | ไม่ได้นับ | อนุญาต | 🟡 เหมือนข้อ 12 |
| 15 | LINE (LY Corp) | หน้าเว็บของบริษัทเอง | `careers.linecorp.com` | ไม่ได้นับ | อนุญาต (ยกเว้นหน้าเก่าปี 2021) | 🟡 เหมือนข้อ 12 |
| 16 | Bitkub | หน้าเว็บของบริษัทเอง | `bitkub.com/en/careers` | - | **ห้ามหน้าประกาศฝึกงานบางหน้า** | ❌ ข้าม |
| 17 | Opn (Omise) | หน้าเว็บของบริษัทเอง | `opn.ooo/careers` | ไม่เจอประกาศใน HTML | ไม่มีไฟล์ | ❌ ยังหาที่มาของข้อมูลไม่เจอ |
| 18 | Pomelo | หน้าเว็บของบริษัทเอง | `pomelofashion.com/careers` | ไม่เจอประกาศใน HTML | มีแค่กฎของ Googlebot | ❌ ยังหาที่มาของข้อมูลไม่เจอ |
| 19 | Shopee / Sea | หน้าเว็บของบริษัทเอง (JS) | `career.sea.com` | - | ไม่มีไฟล์ | ❌ ไม่มี API, หน้าเว็บโหลดด้วย JS |
| 20 | Lazada | หน้าเว็บของบริษัทเอง (JS) | `lazada.com/en/careers` | - | ไม่มีไฟล์ | ❌ ไม่มี API, หน้าเว็บโหลดด้วย JS |

## รอบ 2: ขยายรายชื่อ (2026-12-15)

ลองชื่อบริษัทประมาณ 230 ชื่อบน Greenhouse, Lever, Ashby และ SmartRecruiters (กรองเฉพาะประกาศในไทย)
และลองบริษัทใหญ่ประมาณ 100 รายบน Workday ผ่าน **sitemap ที่ Workday ประกาศไว้ใน robots.txt เอง**
(sitemap คือรายการ URL ที่เว็บตั้งใจให้โปรแกรมอ่าน เลยถือว่าอนุญาตชัดเจน)

| # | บริษัท | ระบบ | ประกาศในไทย | ฝึกงาน | ดึงอัตโนมัติได้? |
|---|---|---|---|---|---|
| 21 | Xendit | Greenhouse (`xendit`) | 5 | 0 | ✅ API ทางการ |
| 22 | Datadog | Greenhouse (`datadog`) | 1 | 0 | ✅ API ทางการ |
| 23 | OKX | Greenhouse (`okx`) | 1 | 0 | ✅ API ทางการ |
| 24 | Airwallex | Ashby (`airwallex`) | 1 | 0 | ✅ API ทางการ |
| 25 | Snowflake | Ashby (`snowflake`) | 1 | 0 | ✅ API ทางการ |
| 26 | Thoughtworks | Ashby (`thoughtworks`) | 1 | 0 | ✅ API ทางการ |
| 27 | Wise | SmartRecruiters (`wise`) | 1 | 0 | ✅ API ทางการ |
| 28 | PwC | Workday sitemap (`pwc.wd3`) | 64 | 5 | ✅ sitemap ที่ประกาศไว้ |
| 29 | LSEG | Workday sitemap (`lseg.wd3`) | 1 | 0 | ✅ sitemap ที่ประกาศไว้ |
| 30 | Chevron | Workday sitemap (`chevron.wd5`) | 1 | 0 | ✅ sitemap ที่ประกาศไว้ |

**รวมดึงอัตโนมัติได้ 20 บริษัท** แต่ประกาศฝึกงานกระจุกอยู่ไม่กี่ที่ ตอนนี้ Agoda มีประกาศฝึกงาน 35 ตำแหน่ง
ส่วนบริษัทที่เพิ่มในรอบ 2 ส่วนใหญ่มีแค่ 1 ตำแหน่งในไทยและไม่ใช่ฝึกงาน

ข้อสรุป: การเดาชื่อบน ATS เพิ่มได้น้อยแล้ว ถ้าอยากได้ประกาศฝึกงานมากกว่านี้ ต้องไปทางแหล่งข้อ 2–4 ใน CLAUDE.md
(หน้า career ของบริษัทเอง, หน้าประกาศของมหาวิทยาลัย, ให้คนส่งประกาศเข้ามาเอง)

## รอบ 3: หาบริษัทผ่าน web search (2026-12-15) → 65 บริษัท

แทนที่จะเดาชื่อ ใช้ web search ค้นประกาศในไทยที่โฮสต์อยู่บน ATS แต่ละเจ้า เช่น ค้นคำว่า "intern Bangkok" ในโดเมน `jobs.lever.co`
แล้วดึงชื่อบัญชีบริษัทออกมาจาก URL ที่เจอ จากนั้นเรียกผ่าน API เดิม
**รายชื่อบริษัททั้งหมดอยู่ใน [`companies.csv`](../companies.csv)** (ไฟล์นี้ไม่ลอกตารางซ้ำ)

ผลรันครั้งแรก: สำเร็จ 58/66 บริษัท ในไทย 841 ตำแหน่ง เป็นฝึกงาน 158 ตำแหน่ง

- โฮสต์ที่เพิ่มเข้ามาเป็น ATS เดิมทั้งหมด robots.txt เช็คไว้แล้วในรอบ 1–2
- ตัด recruiter หรือ aggregator ออก (Jobgether, Cygnify, Build Executive, CXG) เพราะไม่ใช่บริษัทที่จ้างเอง
- **Workday ตอบ 429 ทุกบริษัท** ในวันนี้ น่าจะเป็นเพราะรอบ 2 ยิงลองชื่อไปเยอะ ต้องดูผลรอบพรุ่งนี้ ถ้ายังโดนอีกจะถอด Workday ออก
- IntegrationWorks บน Breezy ตอบ 404 เลยลบออกจากรายชื่อ
- บางบริษัทยังไม่มีประกาศในไทยตอนนี้ (เช่น MAQE, ShopBack) แต่เก็บไว้ในรายชื่อ เพราะเคยประกาศในไทยมาก่อน

## 2026-12-17: ถอด Workday ออก 8 บริษัท

PwC, LSEG, Chevron, Kyndryl, MKS Instruments, AIS, Amex GBT และ Trend Micro ตอบ 429 ตั้งแต่ขอ `robots.txt`
ทั้งจากเครื่อง local และจาก GitHub Actions (IP คนละตัว) และ Amex GBT กับ Trend Micro สลับกันได้บ้างไม่ได้บ้าง
สรุปว่า Workday กันการอ่านอัตโนมัติไว้ ตามกติกา "ถ้าห้ามก็ข้ามไป" จึงถอดออก
เหลือ NXP ตัวเดียว เพราะใช้โดเมน `nxp.myworkdayjobs.com` ที่ยังตอบปกติ ถ้าพังเมื่อไหร่ก็ถอดออกเหมือนกัน
หลังถอดเหลือ **57 บริษัท**

## หมายเหตุ

- **API ทางการ** หมายถึงผู้ให้บริการ ATS ทำเอกสารให้ใช้เปิดเผย (Greenhouse Job Board API, Lever Postings API, SmartRecruiters Posting API)
  ใช้ได้แบบไม่ต้องมี key เพราะเป็นประกาศที่บริษัทตั้งใจเผยแพร่อยู่แล้ว
- **⚠️ endpoint ไม่มีเอกสาร** (Breezy `/json`, Workable v3, BambooHR `careers/list`) เป็น endpoint ที่หน้า career ของเขาเรียกใช้เอง
  robots.txt ไม่ได้ห้าม แต่รูปแบบข้อมูลอาจเปลี่ยนได้โดยไม่แจ้ง ต้องมี test และ alert ตอนข้อมูลพัง (ขั้น 4)
- Workable ตอบ 429 ถ้ายิงไปที่บัญชีที่ไม่มีอยู่บ่อยๆ ห้ามเดาชื่อบัญชี ให้เอาชื่อจากลิงก์ในหน้า career ของบริษัทเท่านั้น
- SmartRecruiters / Workable / Breezy ตอบ 200 แม้ไม่มีบัญชีนั้นอยู่จริง (ได้ลิสต์ว่างกลับมา) ต้องเช็คว่ามีประกาศและชื่อบริษัทตรงจริง
  (ตัวอย่าง: `bluebik` บน SmartRecruiters เป็นบริษัทในอินเดีย ไม่ใช่ Bluebik ไทย)
- ยังไม่ได้อ่าน ToS ฉบับเต็มของหน้า career ของบริษัท (ข้อ 11–15) ต้องอ่านก่อนเขียน connector สำหรับกลุ่มนี้
- จำนวนประกาศจะเปลี่ยนทุกวัน ตัวเลขในตารางเป็นของวันที่เช็คเท่านั้น
