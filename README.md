# Thai Tech Internship Tracker

ตัวรวมประกาศฝึกงานในไทย ดึงจาก public job board API ของบริษัทโดยตรง (ไม่ scrape JobsDB / LinkedIn / Facebook)
รายชื่อบริษัทอยู่ใน [`companies.csv`](companies.csv) แหล่งข้อมูลและกติกาอยู่ใน [`docs/sources.md`](docs/sources.md)

```
pip install -r requirements.txt
python -m tracker
```

หรือรันผ่าน Docker (ไม่ต้องติดตั้ง Python):

```
docker build -t tracker .
docker run --rm -v "$PWD:/app" tracker                      # ดึงข้อมูลแล้วอัปเดต README
docker run --rm tracker python -m pytest -q                 # รัน test
```

GitHub Actions รันให้อัตโนมัติทุกวันตอน 08:00 เวลาไทย ([`daily.yml`](.github/workflows/daily.yml))
และรัน test ทุกครั้งที่ push ([`ci.yml`](.github/workflows/ci.yml))

## ประกาศฝึกงาน

<!-- jobs:start -->
อัปเดต 2026-12-21 · ติดตาม 57 บริษัท · ประกาศในไทย 789 ตำแหน่ง · ฝึกงาน 121 ตำแหน่ง

| บริษัท | ตำแหน่ง | สถานที่ | เจอครั้งแรก |
|---|---|---|---|
| AFRY | [Internship with LNG & Green Fuels Projects](https://jobs.smartrecruiters.com/AFRY/744000046822943) | Bangkok, Thailand | 2026-12-15 |
| AFRY | [Renewable Energy / Wind Power Intern](https://jobs.smartrecruiters.com/AFRY/744000152427597) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Back-end Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8335928) | Bangkok based | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Data Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8335925) | Bangkok based | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Data Pipeline Intern BKK](https://job-boards.greenhouse.io/agoda/jobs/8358205) | Bangkok based | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Data Platform Intern, Devops](https://job-boards.greenhouse.io/agoda/jobs/8358246) | Bangkok based | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Full-stack Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8358252) | Bangkok based | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Infrastructure Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8335941) | Bangkok | 2026-12-15 |
| Agoda | [[Cooperative Internship 2027] Security Analyst Intern, Security team](https://job-boards.greenhouse.io/agoda/jobs/8305482) | Bangkok | 2026-12-15 |
| Agoda | [[MBA Summer Internship 2027] CEG Project Management Intern (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335900) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Back-end Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8358244) | Bangkok based | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Back-end Internship BKK, GPT Tools](https://job-boards.greenhouse.io/agoda/jobs/8355555) | Bangkok based | 2026-12-15 |
| Agoda | [[Summer Internship 2027] CEG Data Analytics Intern (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335899) | Bangkok | 2026-12-15 |
| Agoda | [[Summer Internship 2027] CEG Project Management Intern - Commercial (Non-technical) (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335897) | Bangkok | 2026-12-15 |
| Agoda | [[Summer Internship 2027] CEG Project Management Intern, Technical (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335898) | Bangkok | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Corporate Strategy Intern](https://job-boards.greenhouse.io/agoda/jobs/8329779) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Data Platform Intern, Devops](https://job-boards.greenhouse.io/agoda/jobs/8335927) | Bangkok based | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Finance Intern, Marketing Procurement (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335901) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Full-stack Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8335922) | Bangkok based | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Infrastructure Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8358261) | Bangkok | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Legal Intern, Employment & Corporate Governance (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8355617) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Legal Operations Intern (Bangkok Based)](https://job-boards.greenhouse.io/agoda/jobs/8335915) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Marketing Analyst Intern](https://job-boards.greenhouse.io/agoda/jobs/8357813) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Marketing Intern, Creative Design](https://job-boards.greenhouse.io/agoda/jobs/8419880) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Marketing Intern, Event & Experiential Marketing](https://job-boards.greenhouse.io/agoda/jobs/8357910) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] People Intern, Learning and Development](https://job-boards.greenhouse.io/agoda/jobs/8305510) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] People Services Intern](https://job-boards.greenhouse.io/agoda/jobs/8475767) | Bangkok, Thailand | 2026-12-17 |
| Agoda | [[Summer Internship 2027] Supply Analytics Intern ](https://job-boards.greenhouse.io/agoda/jobs/8358027) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Flights Intern ](https://job-boards.greenhouse.io/agoda/jobs/8364743) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Full-stack Internship BKK](https://job-boards.greenhouse.io/agoda/jobs/8335924) | Bangkok based | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Growth Intern ](https://job-boards.greenhouse.io/agoda/jobs/8358031) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Intern, B2B](https://job-boards.greenhouse.io/agoda/jobs/8357825) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Intern, Learning & Development](https://job-boards.greenhouse.io/agoda/jobs/8358028) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Intern, Partner Programs](https://job-boards.greenhouse.io/agoda/jobs/8357826) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Intern, RMO](https://job-boards.greenhouse.io/agoda/jobs/8358017) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Supply Operations Intern ](https://job-boards.greenhouse.io/agoda/jobs/8358032) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Sustainability Intern](https://job-boards.greenhouse.io/agoda/jobs/8305517) | Bangkok, Thailand | 2026-12-15 |
| Agoda | [[Summer Internship 2027] Thailand Government Affairs Intern](https://job-boards.greenhouse.io/agoda/jobs/8357802) | Bangkok, Thailand | 2026-12-15 |
| Bosch | [ Internship 2027,PS-GH/ENG5-TH Test & Software Engineer (R&D Engineering Laboratory)](https://jobs.smartrecruiters.com/BoschGroup/744000166377818) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [2025 Internship - Technical Engineering responsibility (RBTY/TER)](https://jobs.smartrecruiters.com/BoschGroup/744000046811555) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [2026 Internship, SAP S/4HANA Transformation Project Coordinator (AmaP/ICO)](https://jobs.smartrecruiters.com/BoschGroup/744000142837878) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Administrative & Front Desk Intern, Facility Management](https://jobs.smartrecruiters.com/BoschGroup/744000167118779) | Klong Toei, Thailand | 2026-12-17 |
| Bosch | [Industrial Engineering Internship 2027 (AmaP/BPS)](https://jobs.smartrecruiters.com/BoschGroup/744000161018189) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2025, Technical Engineering Function, Chassis System (RBTY/TEF11) VM-VDS](https://jobs.smartrecruiters.com/BoschGroup/744000036953182) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026 (International), Production and Process Engineer, Power Solutions (HmjP/MOE3)](https://jobs.smartrecruiters.com/BoschGroup/744000103638294) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026 and 2027, Customer Team Region (MA/CRA-AZ)](https://jobs.smartrecruiters.com/BoschGroup/744000096950347) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Deployment of Business Excellence (BPS, CIP, LEAN, Systems), Power Solution (HmjP/DBE)](https://jobs.smartrecruiters.com/BoschGroup/744000104379504) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Engineering Mechanics and Hydraulic (VM/EMH1-TH)_Q2](https://jobs.smartrecruiters.com/BoschGroup/744000109636694) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Engineering Mechanics and Hydraulic (VM/EMH1-TH)_Q3&Q4](https://jobs.smartrecruiters.com/BoschGroup/744000109453254) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Finance and Accounting Support (GS/OBC1-APAC225)](https://jobs.smartrecruiters.com/BoschGroup/744000109442105) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Finance and Accounting Support (GS/OSP28-APAC2)](https://jobs.smartrecruiters.com/BoschGroup/744000109442205) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Health, Safety and Environmental, Power Solutions (HmjP/HSE)](https://jobs.smartrecruiters.com/BoschGroup/744000126242363) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Human Resources, (Payroll)](https://jobs.smartrecruiters.com/BoschGroup/744000144437169) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Industrial Engineering, Power Solutions (HmjP/TEF61)](https://jobs.smartrecruiters.com/BoschGroup/744000113981536) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Logistic Packaging Engineer (RBTY/LOM)](https://jobs.smartrecruiters.com/BoschGroup/744000108953514) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Logistic Quality (RBTY/LOG)](https://jobs.smartrecruiters.com/BoschGroup/744000108951112) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Logistics Digitalization, Power Solutions (HmjP/LOI)](https://jobs.smartrecruiters.com/BoschGroup/744000103638354) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Logistics planning, Power Solutions (M/LOP3-EA)](https://jobs.smartrecruiters.com/BoschGroup/744000101793142) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, M/PQT2-AZ, Purchasing Quality](https://jobs.smartrecruiters.com/BoschGroup/744000102005504) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Machine Maintenance (RBTY/TEF4)](https://jobs.smartrecruiters.com/BoschGroup/744000099079366) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Manufacturing Project, Engineering in Manufacturing, Electrified Motion (HmjP/PJ-EM)](https://jobs.smartrecruiters.com/BoschGroup/744000101797724) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Mobility Solutions Purchasing Direct Material ASEAN (M/PUR-AZ)](https://jobs.smartrecruiters.com/BoschGroup/744000108401379) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Mold and Die Engineering, Power Solutions (HmjP/TEF2)](https://jobs.smartrecruiters.com/BoschGroup/744000113980026) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Product Quality Management, Power Solutions (PS/QMM1.1-HmjP)](https://jobs.smartrecruiters.com/BoschGroup/744000105052540) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Product Quality Management, Power Solutions (PS/QMM1.2-HmjP)](https://jobs.smartrecruiters.com/BoschGroup/744000105052049) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Purchasing Project Management, Power Solutions (M/PPS-GH22)](https://jobs.smartrecruiters.com/BoschGroup/744000104196714) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Quality Engineer Project (AmaP/QMM7)](https://jobs.smartrecruiters.com/BoschGroup/744000122198329) | Tambon Mapyangphon, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Quality Management System, PowerSolutions (PS/QMM-HmjP)](https://jobs.smartrecruiters.com/BoschGroup/744000092208884) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, R&D Engineering Inspection (Vocational), Power Solutions (PS-GH/ENG3-TH)](https://jobs.smartrecruiters.com/BoschGroup/744000095016494) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, R&D Engineering Laboratory PS-GH/ENG5-TH (Diploma) ](https://jobs.smartrecruiters.com/BoschGroup/744000106768225) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026, Technical Engineering, Wiper system and Thermal system (RBTY/TEF1)](https://jobs.smartrecruiters.com/BoschGroup/744000095016504) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026,Purchasing Quality (M/PUQ-AmaP)](https://jobs.smartrecruiters.com/BoschGroup/744000101770096) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026-2027, Account Payable (GS/OSP27-APAC2)](https://jobs.smartrecruiters.com/BoschGroup/744000157960568) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2026-2027, Product Data Management & SKU Creation, Power Tools (PT/STH)](https://jobs.smartrecruiters.com/BoschGroup/744000164733768) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2027 (International), Engineering in Manufacturing, Power Solutions (HmjP/PJM1)](https://jobs.smartrecruiters.com/BoschGroup/744000165159099) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Administration Executive (DCEA/STH)](https://jobs.smartrecruiters.com/BoschGroup/744000153089795) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Controlling & Financial Analyst](https://jobs.smartrecruiters.com/BoschGroup/744000162075914) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Customer Quality Management (AmaP/QMM1)](https://jobs.smartrecruiters.com/BoschGroup/744000162077116) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Engineering Mechanics and Hydraulic (VM/EMH1-TH)_Q1 to Q4](https://jobs.smartrecruiters.com/BoschGroup/744000165931288) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Engineering in Manufacturing (Connector Assembly), Power Solutions (HmjP/MOE1.2)](https://jobs.smartrecruiters.com/BoschGroup/744000164947509) | Rayong, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Engineering in Manufacturing (Injection Molding), Power Solution (HmjP/MOE1.1)](https://jobs.smartrecruiters.com/BoschGroup/744000167077338) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Engineering in Manufacturing and Project Management, Power Solutions (HmjP/MOE3.2)](https://jobs.smartrecruiters.com/BoschGroup/744000164511266) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Health, Safety and Environmental, Power Solutions (HmjP/HSE)](https://jobs.smartrecruiters.com/BoschGroup/744000165931358) | Ta-Sit, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Human Resouces and Internship Management, Power Solutions (HmjP/HRL)](https://jobs.smartrecruiters.com/BoschGroup/744000156222849) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Human Resources - Expat Management (C/PJ-HRSTH)](https://jobs.smartrecruiters.com/BoschGroup/744000167092178) | Khet Khlong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Human Resources - Internship & Expat Management (C/PJ-HRSTH)](https://jobs.smartrecruiters.com/BoschGroup/744000167091903) | Khet Khlong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Manufacturing Digitalization (AmaP/TEF-MFD)](https://jobs.smartrecruiters.com/BoschGroup/744000166376901) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Manufacturing Project, Engineering in Manufacturing, Power Solution (HmjP/PJM1)](https://jobs.smartrecruiters.com/BoschGroup/744000166377628) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Marketing (DCEA/MKT)](https://jobs.smartrecruiters.com/BoschGroup/744000165929561) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Marketing Communication & E-commerce, Mobility Aftermarket Division](https://jobs.smartrecruiters.com/BoschGroup/744000157965990) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, PS-GH/ENG5-TH Fuel and Chemical R&D Engineering Laboratory ](https://jobs.smartrecruiters.com/BoschGroup/744000166377738) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Payroll Administration, Power Solutions (HmjP/HRL)](https://jobs.smartrecruiters.com/BoschGroup/744000154936021) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Purchasing - Internship Purchasing Project Management for Plastic Injection (M/PPS-CC)](https://jobs.smartrecruiters.com/BoschGroup/744000165701575) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, R&D Engineering Design, Power Solutions (PS-GH/ENG1-TH)](https://jobs.smartrecruiters.com/BoschGroup/744000167091830) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, R&D Engineering Material Laboratory, Power Solutions (PS-GH/ENG2-TH)](https://jobs.smartrecruiters.com/BoschGroup/744000144682388) | Rayong, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Sales Department, Power Solutions (PS/SAZ)](https://jobs.smartrecruiters.com/BoschGroup/744000166377928) | Klong Toei, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Test Engineering (VM/EMH4-TH)](https://jobs.smartrecruiters.com/BoschGroup/744000166207639) | Amata city Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027, Value Stream Quality Management (AmaP/QMM1)](https://jobs.smartrecruiters.com/BoschGroup/744000162073604) | Amata City Rayong Industrial Estate, Thailand | 2026-12-15 |
| Bosch | [Internship 2027,PS-GH/ENG5-TH Technician R&D Engineering Laboratory (Diploma)](https://jobs.smartrecruiters.com/BoschGroup/744000167134564) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-17 |
| Bosch | [Internship 2027,PS-GH/ENG5-TH-Internship Administrative staff R&D Engineering Laboratory  (Diploma)](https://jobs.smartrecruiters.com/BoschGroup/744000167130333) | Hemaraj Eastern Seaboard Industrial Estate, Thailand | 2026-12-17 |
| Bosch | [Internship 2027/2028, Customer Team Region (MA/CEA3-AZ)](https://jobs.smartrecruiters.com/BoschGroup/744000165928928) | Khet Khlong Toei, Thailand | 2026-12-15 |
| CloudCommerce | [Accounting Intern](https://cloudcommerce.breezy.hr/p/0529d3108fce-accounting-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Business Development Intern](https://cloudcommerce.breezy.hr/p/d9b5895d5534-business-development-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Customer Service Intern](https://cloudcommerce.breezy.hr/p/a2cce0f7d3e3-customer-service-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Fullstack Developer Intern](https://cloudcommerce.breezy.hr/p/a60a3a8e3173-fullstack-developer-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Graphic Design Intern](https://cloudcommerce.breezy.hr/p/f6c4d166741d-graphic-design-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [HR Intern - Recruitment](https://cloudcommerce.breezy.hr/p/e9d4fe3d5b08-hr-intern-recruitment) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Influencer Coordinator Intern (Kollab)](https://cloudcommerce.breezy.hr/p/262d77607d69-influencer-coordinator-intern-kollab) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Marketing Intern](https://cloudcommerce.breezy.hr/p/b324fc1b138b-marketing-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Operation Customer Service Intern](https://cloudcommerce.breezy.hr/p/0ed4dbd3befe-operation-customer-service-intern) | Nonthaburi, Thailand | 2026-12-15 |
| CloudCommerce | [Retail Intern](https://cloudcommerce.breezy.hr/p/32e68d415342-retail-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Software Tester Intern](https://cloudcommerce.breezy.hr/p/d53527ec31b8-software-tester-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Video Editor Intern](https://cloudcommerce.breezy.hr/p/d465584bd786-video-editor-intern) | Bangkok, Thailand | 2026-12-15 |
| CloudCommerce | [Warehouse Intern](https://cloudcommerce.breezy.hr/p/7d0d2d4ac758-warehouse-intern) | Nonthaburi, Thailand | 2026-12-15 |
| Finnomena | [Strategy Intern](https://finnomena.bamboohr.com/careers/255) | Pathum Wan, Bangkok | 2026-12-15 |
| LEARN Corporation | [Content Marketing Intern](https://learn-corporation.breezy.hr/p/aa780d185e05-content-marketing-intern) | Bangkok, Thailand | 2026-12-15 |
| LEARN Corporation | [Social Media & Content Intern](https://learn-corporation.breezy.hr/p/f90e2bb280f1-social-media-content-intern) | Bangkok, Thailand | 2026-12-15 |
| Lalamove | [Global Trainee Program 2027 (Hong Kong based)](https://jobs.lever.co/lalamove/275b05b9-ffc1-4e5f-8618-0f59c06b2dfc) | Bangkok; Bangkok | 2026-12-15 |
| Sertis | [Data Scientist Intern](https://job-boards.greenhouse.io/sertis/jobs/8843973002) | Bangkok, Bangkok Metropolis, Thailand | 2026-12-15 |
| Sertis | [Human Resources Partner Intern](https://job-boards.greenhouse.io/sertis/jobs/8918744002) | Bangkok, Bangkok Metropolis, Thailand | 2026-12-15 |
| Sertis | [Software Engineer Intern](https://job-boards.greenhouse.io/sertis/jobs/8970273002) | Bangkok, Bangkok Metropolis, Thailand | 2026-12-15 |
<!-- jobs:end -->
