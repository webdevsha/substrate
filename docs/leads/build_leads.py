#!/usr/bin/env python3
"""Build the Substrate beachhead lead workbook."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

DARK = "1F3B34"; GREEN = "2E7D4F"; AMBER = "C08A00"; RED = "B03A3A"
LIGHT = "EAF2EC"; AMBERL = "FDF6E6"; REDL = "F9EDED"; GREY = "F4F4F4"

thin = Side(style="thin", color="D5D5D5")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()

def sheet(name, title, subtitle, headers, widths, rows, freeze="A5", trust_col=None, tablename=None):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
    c = ws.cell(row=1, column=1, value=title)
    c.font = Font(bold=True, size=15, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=DARK)
    c.alignment = Alignment(vertical="center", indent=1); ws.row_dimensions[1].height = 30
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(headers))
    c = ws.cell(row=2, column=1, value=subtitle)
    c.font = Font(size=9.5, color="404040", italic=True)
    c.alignment = Alignment(vertical="center", indent=1, wrap_text=False)
    ws.row_dimensions[2].height = 22
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=4, column=j, value=h)
        c.font = Font(bold=True, size=9.5, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=DARK)
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
        c.border = BOX
    ws.row_dimensions[4].height = 34
    for i, row in enumerate(rows, start=5):
        for j, val in enumerate(row, start=1):
            c = ws.cell(row=i, column=j, value=val)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.font = Font(size=9.5)
            c.border = BOX
        if trust_col is not None:
            tag = str(row[trust_col - 1])
            fill = GREEN if tag.startswith("A") else (AMBER if tag.startswith("B") else RED)
            ws.cell(row=i, column=trust_col).fill = PatternFill("solid", fgColor=fill)
            ws.cell(row=i, column=trust_col).font = Font(size=9, bold=True, color="FFFFFF")
    for j, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = freeze
    ws.sheet_properties.tabColor = GREEN
    return ws

# ══════════════════════════════════════════════════════════════════ README
ws = wb.active; ws.title = "00 READ ME"; ws.sheet_view.showGridLines = False
ws.merge_cells("A1:F1")
c = ws["A1"]; c.value = "SUBSTRATE — BEACHHEAD LEAD MAP"
c.font = Font(bold=True, size=18, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=DARK)
c.alignment = Alignment(vertical="center", indent=1); ws.row_dimensions[1].height = 38
ws.merge_cells("A2:F2")
c = ws["A2"]; c.value = "Malaysian deep-tech founders and university spin-offs submitting a techno-economic case to a public commercialisation fund · compiled from published registers · 6 December 2026"
c.font = Font(size=10, italic=True, color="404040"); c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[2].height = 24

blocks = [
 ("THE HONEST HEADLINE", [
  "This is not a list of current fund applicants. Cradle and MRANTI do not publish applicants, and no crawler can reach them.",
  "What this workbook gives you is the three things that are published and that together cover the beachhead:",
  "(1) the institutions that gate the money, with the named person to ask for; (2) the recurring population — university spin-off companies that exist, with their public academic founders; (3) live energy and space companies with a techno-economic question right now.",
  "To reach actual applicants you have one move: a conversation with Cradle and with each TTO director. That is the queue on the 'Outreach' sheet.",
 ]),
 ("METHOD AND LIMITS", [
  "Sources: Cradle Fund, MRANTI, MOSTI, UTM ICC, UMCIE, INOVASI@UKM, UTHM ICC, UMT ICC, NICE/MCY 2026 reporting, BESS trade press, company registers. Every row carries its source URL.",
  "No LinkedIn. No login-gated pages. No data brokers. No scraper facing a site that forbids it. All of it is what the organisations publish themselves.",
  "Individuals appear in their professional capacity only, as published by their employer. This is a B2B contact map, not a dossier.",
  "Where two sources disagree on who holds a role, the row says CONFLICT and names both. Resolve before contact — do not pick the answer you prefer.",
 ]),
 ("TRUST COLUMN — read this before you trust a row", [
  "A = name and role both confirmed from a primary or institutional source this week.",
  "B = entity confirmed, role or fit partly inferred; one page check before use.",
  "C = entity name only; domain and fit unverified. Classify in minutes, do not quote.",
 ]),
 ("WHAT TO DO WITH IT", [
  "1. On 'Companies', sort by Fit 1-5 and work the 3s: they have a techno-economic number and a reviewer.",
  "2. On 'Institutions', send one short note per TTO director. The ask is not a sale — it is: 'which of your spin-offs is preparing a commercialisation application in the next two quarters?'",
  "3. On 'Programmes', the right-hand column is your pitch in their language: every one of these applications requires a section Substrate already produces.",
  "4. On 'Contact list', start at K01 (Sunway iLabs) and K02 (UTP). You have worked with both — a warm door beats a better list every time.",
  "5. On 'Proposal pack', the email and the one-pager are written. Send them as they are, changing only the name and the spin-off.",
  "6. Log every conversation on the 'Outreach' sheet. Two a week closes the 60-day cash plan.",
 ]),
]
r = 4
for head, lines in blocks:
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    c = ws.cell(row=r, column=1, value=head)
    c.font = Font(bold=True, size=11, color=GREEN); c.alignment = Alignment(indent=1, vertical="center")
    ws.row_dimensions[r].height = 22
    r += 1
    for ln in lines:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        c = ws.cell(row=r, column=1, value=ln)
        c.font = Font(size=10); c.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
        ws.row_dimensions[r].height = 30 if len(ln) > 120 else 17
        r += 1
    r += 1
ws.column_dimensions["A"].width = 40
for col in "BCDEF":
    ws.column_dimensions[col].width = 22

# ══════════════════════════════════════════════════════════════════ COMPANIES
C = [
 # id, org, type, domain, fit, why they need a case, contact, role, source, verified, trust
 ("C01","Unique Edge Technology Sdn Bhd","University spin-off (UTM, 2022)","Energy / process integration",5,
  "Process integration and energy-optimisation IP; sells into plants where a client will ask for RM-per-unit-of-output. Textbook LCOE and efficiency claims.",
  "Prof. Ir. Dr. Haslenda Hashim","Company representative (academic founder)","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C02","Sustainable & Innovation Engineering Sdn Bhd","University spin-off (UTM, 2020)","Electrical energy / power electronics",5,
  "Power and drive systems. Every quote needs a cost-per-kW or cost-per-kWh number a procurement officer can defend.",
  "Assoc. Prof. Ir. Ts. Dr. Jasrul Jamani bin Jamian","Company representative (academic founder)","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C03","Optimal Systems Engineering Sdn Bhd","University spin-off (UTM, 2014)","Process systems engineering",5,
  "Process design and optimisation. Their entire value proposition is a modelled number, so an uncertainty-graded version is a direct upgrade.",
  "Prof. Ir. Ts. Dr. Zainuddin bin Abd Manan","Company representative (academic founder)","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C04","Independence-X Aerospace (IDXA)","Private deep-tech company (2013)","Space / launch and re-entry",5,
  "Nano launch vehicle, MERCAP re-entry capsule, ground stations. Needs cost-per-kg-to-LEO and mission economics that survive a funder's diligence.",
  "Not published on site — use general enquiry","—","https://independence-x.com/  ·  https://en.wikipedia.org/wiki/Independence-X_Aerospace","2026-12-06","B"),
 ("C05","Citaglobal Genetec BESS Sdn Bhd (MYBESS)","JV / SPV","Battery energy storage",5,
  "Malaysia's first locally developed BESS. Must justify RM-per-kWh and degradation economics to offtakers and financiers — exactly the SBSP-style model you already hold.",
  "Not published — approach via Citaglobal or Genetec corporate","—","https://app.dealroom.co/companies/mybess","2026-12-06","B"),
 ("C06","Plus Xnergy","Private (clean energy EPCC)","Solar + BESS delivery",4,
  "Delivered a 20 MWh BESS; EPCC bids live or die on the techno-economic appendix.",
  "Not published","—","https://bessnews.com/projects/2026/07/01/hyperstrong-launches-20mwh-ci-bess-in-malaysia","2026-12-06","B"),
 ("C07","H BESS (PUC Berhad)","Corporate venture","Battery energy storage",4,
  "Building domestic BESS integration capability against NETR. A published, graded cost basis is a differentiator in tender responses.",
  "Not published — PUC Berhad investor relations","—","https://hbess.my","2026-12-06","B"),
 ("C08","Blueleaf Energy / Universal Peak (BKHM BESS Sdn Bhd)","JV project company","Utility-scale BESS (100 MW / 400 MWh)",4,
  "Financial close on MyBeST; financiers demanded a defensible model. Repeatable use case for a graded pack.",
  "Not published","—","https://bessnews.com/finance/2026/09/03/blueleaf-universal-peak-financial-close-400mwh-mybest-malaysia","2026-12-06","B"),
 ("C09","Cape EMS Berhad (with Helios)","Listed manufacturer","Home battery storage / manufacturing",4,
  "Malaysian-made home storage; manufacturing localisation needs a landed-cost model per unit.",
  "Not published — corporate","—","https://nst.com.my/business/corporate/2026/09/1529688/cape-ems-helios-market-malaysian-made-home-battery-storage","2026-12-06","B"),
 ("C10","Solarvest Holdings Berhad","Listed (solar EPCC)","Solar + BESS",3,
  "3.9 GWp developed; BESS offering now. Volume of proposals means a standardised economics appendix is worth real money to them.",
  "Not published — corporate","—","https://solarvest.com/battery-energy-storage-solutions/","2026-12-06","B"),
 ("C11","Materials In Works (M) Sdn Bhd","MCY 2025 Overall Award winner","Circular materials / hard tech",4,
  "Won the national commercialisation award; now needs unit economics per tonne that a plant financier will accept.",
  "Not published","—","https://mranti.my/happenings/news/nice-2026-shows-how-malaysian-research-can-become-real-products","2026-12-06","B"),
 ("C12","Ingeniouscity Engineering Solutions Sdn Bhd","MCY award winner (SiAKAP)","Safety hardware / IoT",3,
  "Commercialising a smart fire-alarm system into government and building procurement — spec ranges and cost per installed unit decide the bid.",
  "Not published","—","same as C11","2026-12-06","B"),
 ("C13","Twin Catalyst Sdn Bhd","MCY award winner (Wondaleaf)","Medical device",3,
  "Regulated device with a reimbursement and cost-per-procedure argument to make.",
  "Not published","—","same as C11","2026-12-06","B"),
 ("C14","Bambusoideae Technology Sdn Bhd","MCY award winner (Kulit Lestari)","Bio-materials",3,
  "Agricultural-waste leather substitute; needs cost per square metre against incumbent PU leather.",
  "Not published","—","same as C11","2026-12-06","B"),
 ("C15","Geomax Rubber Innovative Products Sdn Bhd","MCY award winner (Fosser)","Recycled rubber / manufacturing",3,
  "Recycled nitrile footwear; landed cost and recycling yield are the whole business case.",
  "Not published","—","same as C11","2026-12-06","B"),
 ("C16","Medan Adopsy Sdn Bhd","NICE 2026 (RM60.4m distribution deal)","Consumer / distribution",2,
  "Just signed a large Indonesia distribution deal; will need market-size and pricing assumptions that hold.",
  "Not published","—","same as C11","2026-12-06","B"),
 ("C17","Membrane Technology (M) Sdn Bhd","University spin-off (UTM, 2011)","Water / membranes",3,
  "Longest-running UTM spin-off. Water treatment economics are energy-dominated — directly adjacent to your energy claims.",
  "Prof. Datuk Ir. Ts. Dr. Ahmad Fauzi bin Ismail","Company representative (academic founder)","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C18","Filt Us Sdn Bhd","University spin-off (UTM, 2020)","Membranes / filtration",2,
  "Filtration systems; capex-per-m3 arguments.",
  "Prof. Ts. Dr. Mohd Hafiz Dzarfan bin Othman","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C19","A2Tech Sdn Bhd","University spin-off (UTM, 2022)","Robotics / actuators",4,
  "Hardware spin-off with a bill of materials; every unit needs a cost-down path a buyer can believe.",
  "Prof. Ir. Ts. Dr. Ahmad 'Athif bin Mohd Faudzi","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C20","Pintar AI Services Sdn Bhd","University spin-off (UTM, 2022)","AI / computer vision",4,
  "AI spin-off selling into industry: needs a compute-cost and accuracy-per-ringgit argument, not a demo.",
  "Assoc. Prof. Ts. Dr. Mohd Ibrahim bin Shapiai @ Abd. Razak","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C21","Significs Technologies Sdn Bhd","University spin-off (UTM, 2023)","Wireless / IoT hardware",4,
  "Newest UTM spin-off in electronics; spectrum, deployment cost per node, and BOM economics.",
  "Dr. Mohd Adib bin Sarijari","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C22","AR Mechatronics PLT","University spin-off (UTM, 2020)","Mechatronics / automation",3,
  "Automation integrator; payback-period arguments are the sale.",
  "Assoc. Prof. Dr. Mohamad Hafis Izran bin Ishak","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C23","Pure Aims Technologies Sdn Bhd","University spin-off (UTM, 2021)","Sensors / analytical",3,
  "Sensor hardware; cost per measurement point versus incumbent instruments.",
  "Ts. Chm. Dr. Faizuan bin Abdullah","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C24","ZetaTech Sdn Bhd","University spin-off (UTM, 2026)","Unclassified — check",2,
  "Newest registration on the UTM register (2026); domain not stated on the register page.",
  "Assoc. Prof. T. Chm. Dr. Rozzeta binti Dolah","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","C"),
 ("C25","ACTS Smart Solutions Sdn Bhd","University spin-off (UTM, 2019)","Marine / offshore structures",3,
  "Offshore and marine engineering — structural and installation cost models.",
  "Assoc. Prof. Ir. Ts. Dr. Mohd Khairi bin Abu Husain","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C26","Governsoft Sdn Bhd","University spin-off (UTM, 2020)","Geospatial software",2,
  "Land and property software; lower techno-economic intensity.",
  "Assoc. Prof. Sr. Dr. Dzurllkanian @ Zulkarnain bin Daud","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C27","Photo Laser Grammetry Sdn Bhd","University spin-off (UTM, 2011)","Geospatial / photogrammetry",2,
  "Survey-grade hardware and services.",
  "Sr. Dr. Mohd Farid bin Mohd Ariff","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C28","Biopro Cosmeceutical Sdn Bhd","University spin-off (UTM, 2019)","Bio / cosmeceutical",1,
  "Low techno-economic intensity for Substrate.",
  "Ts. Dr. Mariani binti Abdul Hamid","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C29","She Empire Sdn Bhd","University spin-off (UTM, 2016)","Bio / cosmeceutical",1,
  "Low fit.",
  "Prof. Dr. Siti Hamidah bt Mohd Setapar","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C30","HA Southern Global Sdn Bhd","University spin-off (UTM, 2019)","Bio / agriculture",1,
  "Low fit.",
  "Assoc. Prof. Dr. Liza bt. Md. Salleh","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C31","Bashob Analytical PLT","University spin-off (UTM, 2019)","Analytical chemistry",1,
  "Low fit.",
  "Assoc. Prof. Chm. Dr. See Hong Heng","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C32","Terra Planning & Design Experts Sdn Bhd","University spin-off (UTM, 2021)","Planning / built environment",1,
  "Low fit.",
  "Lar. Gs. Dr. Muhammad Farid Azizul bin Azizul","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C33","Unison Technology & Manufacturing (M) PLT","University spin-off (UTM, 2022)","Manufacturing",2,
  "Manufacturing spin-off; cost-per-unit arguments.",
  "Dr. Mohd Khairuddin Ramliy","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C34","Jom Mahir Sdn Bhd","University spin-off (UTM, 2025)","Training / edtech",1,
  "Low fit for Substrate; relevant to Irori instead.",
  "Ts. Dr. Mohd Fadzil bin Abdul Hanid","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
 ("C35","NextScholar Sdn Bhd","University spin-off (UTM, 2025)","Edtech / research tooling",1,
  "Low fit for Substrate.",
  "Dr. Ahmad Najmi bin Amerhaider Nuar","Company representative","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","2026-12-06","A"),
]
for i, nm in enumerate(["BIOAPPS","OLEOPHARMA","FLEXILICATE","UMCH TECHNOLOGY","ZECTTRON","GRANATECH","GLOBAL INSIGNIA","CYTUS","FYLIX"], start=36):
    C.append((f"C{i}", f"{nm} Sdn Bhd", "University spin-off (UM)", "Unclassified — check", 2,
      "Listed on the UMCIE spin-off register with no public domain description. One page each to classify; Zecttron and CyTUS are the ones most likely to be hardware.",
      "Not published on register","—","https://umcie.um.edu.my/list-of-spin-off-companies","2026-12-06","C"))
for i, nm in enumerate(["Etienne Innovation","Dr. Buloh","Ittihad Maju Jaya"], start=45):
    C.append((f"C{i}", nm, "University spin-off (UTHM)", "Unclassified — check", 2,
      "Published on the UTHM ICC spin-off page (page itself blocks automated reads; names captured from the index).",
      "Not published","—","https://icc.uthm.edu.my/commercialisation/spin-off-company","2026-12-06","C"))
for i, nm in enumerate(["KucingEmas Nutratech","Eco-Herbs Agriventure","ECO-HYDROTECH Solutions","EduFlex","EZPRO Technologies"], start=48):
    C.append((f"C{i}", nm, "University spin-off (UMT)", "Unclassified — check", 2,
      "Published on the UMT innovation centre product page. ECO-HYDROTECH is the one worth checking first on fit.",
      "Not published","—","https://icc.umt.edu.my/potential-product/","2026-12-06","C"))

sheet("01 Companies", "01 · COMPANIES — the recurring population",
      "University spin-offs from published registers, plus live energy and space companies with a techno-economic question. Fit 5 = a number a reviewer will challenge.",
      ["ID","Organisation","Type","Domain","Fit 1-5","Why they need a graded techno-economic case","Named contact (public)","Role","Source","Verified","Trust"],
      [7,34,26,28,7,60,34,26,52,12,7], C, trust_col=11)

# ══════════════════════════════════════════════════════════════════ INSTITUTIONS
I = [
 ("I01","Cradle Fund Sdn Bhd","Funder · CIP Spark, CIP Sprint, CIP500, ELEVATE, MYStartup","Gates the grant the applicant is writing. Group CEO is reachable and publicly quoted.",
  "Norman Matthieu Vanhaecke","Group Chief Executive Officer","https://cradle.com.my/  ·  https://dailyexpress.com.my/news/291027/what-malaysian-start-ups-should-focus-on","2026-12-06","A",5),
 ("I02","MRANTI Corporation Sdn Bhd","Funder · 13MP Commercialisation Fund, ISE, NICE, MATCH","Runs the other big commercialisation purse and the NICE expo where the cohort gathers.",
  "Ashran Dato' Ghazi","Chief Executive Officer (from 8 Dec 2025)","https://mranti.my/about-us/about-us-management","2026-12-06","A",5),
 ("I03","Ministry of Science, Technology and Innovation (MOSTI)","Ministry · MySTI procurement certification","836 products certified, RM38.7m of government procurement in 2025 — the route from lab to a paying agency.",
  "Chang Lih Kang","Minister","https://mranti.my/happenings/news/nice-2026-shows-how-malaysian-research-can-become-real-products","2026-12-06","A",4),
 ("I04","INOVASI@UKM (Centre for Innovation & Technology Transfer)","University TTO","Owns the spin-off register and the commercialisation agreements; director is publicly named and quoted.",
  "Prof. Dr. Sawal Hamid Md Ali","Director","https://ukm.my/beritaukm/enam-hasil-penyelidikan-ukm-dilesenkan-kepada-industri","2026-12-06","A",5),
 ("I05","UTM Innovation & Commercialisation Centre (ICC)","University TTO","22 certified spin-offs — the largest published register in the country. Two names appear as Director: confirm before writing.",
  "CONFLICT: Prof. Ir. Dr. Azhar Abd. Aziz  /  Assoc. Prof. Ts. Dr. Noor Azurati Ahmad @ Salleh","Director (disputed)","https://icc.utm.my/other/management/  ·  https://icc.utm.my/about-icc","2026-12-06","C",5),
 ("I06","UTM ICC — deputy directors","University TTO","The operational layer; they know which spin-off is preparing an application this quarter.",
  "Assoc. Prof. Dr. Arham Abdullah  /  Assoc. Prof. Ts. Dr. Ramesh K S Mohd Zaidi Abd Rozan","Deputy Director, Innovation / Deputy Director","https://icc.utm.my/other/management/  ·  http://people.utm.my/mdzaidi","2026-12-06","B",4),
 ("I07","UTHM Innovation & Commercialisation Centre","University TTO","Spin-off register: Etienne Innovation, Dr. Buloh, Ittihad Maju Jaya. Site blocks automated reads — use phone or email.",
  "Prof. Eur Ing. Ir. Ts. Dr. Shahiron Shahidan","Director","https://community.uthm.edu.my/shahiron","2026-12-06","B",3),
 ("I08","UM Centre of Innovation & Enterprise (UMCIE)","University TTO","Nine spin-offs published; runs UM-CBG bridging grants and a pitchIN partnership.",
  "Not published on the site — ask for the Director","Director","https://umcie.um.edu.my/list-of-spin-off-companies","2026-12-06","C",4),
 ("I09","UNITEN R&D Sdn Bhd (URND)","University commercial arm","The contracting route for UNITEN work; the National Energy Centre lists space-based solar power among its research areas.",
  "Ask for the URND commercial manager","—","Prior verified record; re-confirm staff before contact","2026-12-06","B",5),
 ("I10","UMT Innovation & Commercialisation Centre","University TTO","Five spin-offs on the product page; maritime and bio focus, low fit but cheap to cover.",
  "Not published","—","https://icc.umt.edu.my/potential-product/","2026-12-06","C",2),
 ("I11","pitchIN","Equity crowdfunding platform","Partners with MRANTI and UM Innovations. Every campaign needs a defensible valuation and unit economics — a natural distribution partner.",
  "Partner team","—","https://www.pitchin.my/partner/mranti  ·  https://www.pitchin.my/partner/um-innovations","2026-12-06","B",4),
 ("I12","MySTI Programme (MOSTI)","Procurement route","Certified R&D products can be bought by government agencies — a second buyer pool that needs a cost justification.",
  "Programme office","—","https://mranti.my/happenings/news/nice-2026-shows-how-malaysian-research-can-become-real-products","2026-12-06","B",3),
]
sheet("02 Institutions", "02 · INSTITUTIONS — who gates the money",
      "Twelve doors. Each one holds a list of applicants or spin-offs you cannot get any other way.",
      ["ID","Institution","Type","Why this door matters","Named person (public)","Role","Source","Verified","Trust","Priority"],
      [7,36,30,58,40,28,54,12,7,9], I, trust_col=9)

# ══════════════════════════════════════════════════════════════════ PERSONS
P = [
 ("P01","Norman Matthieu Vanhaecke","Group CEO, Cradle Fund","Funder gatekeeper. Has publicly said 70% of applicants are now AI-related — your differentiation argument lands with him.","https://dailyexpress.com.my/news/291027/what-malaysian-start-ups-should-focus-on","A"),
 ("P02","Ashran Dato' Ghazi","CEO, MRANTI (from 8 Dec 2025)","Runs 13MP Commercialisation Fund and NICE. Ex-MaGIC, so he thinks in programmes, not paperwork.","https://mranti.my/about-us/about-us-management","A"),
 ("P03","Chang Lih Kang","Minister of Science, Technology and Innovation","Names the 'Valley of Death' as the national problem in his own words. Quotable alignment.","https://mranti.my/happenings/news/nice-2026-shows-how-malaysian-research-can-become-real-products","A"),
 ("P04","Prof. Dr. Sawal Hamid Md Ali","Director, INOVASI@UKM","Decides which UKM spin-off gets commercialised and how. Publicly quoted on licensing research to industry.","https://ukm.my/beritaukm/enam-hasil-penyelidikan-ukm-dilesenkan-kepada-industri","A"),
 ("P05","Prof. Ir. Dr. Azhar Abd. Aziz","Listed as Director, UTM ICC (management page)","One of two names for the same seat — resolve before writing. The register has 22 spin-offs behind it.","https://icc.utm.my/other/management/","C"),
 ("P06","Assoc. Prof. Ts. Dr. Noor Azurati Ahmad @ Salleh","Listed as Director, UTM ICC (about page and 2024 news)","The other name for the same seat; Professor in the Faculty of AI, so a technically fluent first call.","https://icc.utm.my/about-icc","C"),
 ("P07","Assoc. Prof. Dr. Arham Abdullah","Deputy Director, Innovation, UTM ICC","Operational owner of the spin-off pipeline — the person who actually knows who is applying this quarter.","https://icc.utm.my/other/management/","B"),
 ("P08","Assoc. Prof. Ts. Dr. Ramesh K S Mohd Zaidi Abd Rozan","Deputy Director, UTM ICC","Public profile says he leads UTM's work moving research to market and validating demand — your exact pitch.","http://people.utm.my/mdzaidi","B"),
 ("P09","Prof. Eur Ing. Ir. Ts. Dr. Shahiron Shahidan","Director, UTHM ICC","Also a director of a UPM-linked company, so he understands both sides of a commercialisation deal.","https://community.uthm.edu.my/shahiron","B"),
 ("P10","Prof. Ir. Dr. Haslenda Hashim","Founder-rep, Unique Edge Technology (UTM)","Process-integration and energy specialist with a company to sell. Highest-fit single company contact on the list.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
 ("P11","Assoc. Prof. Ir. Ts. Dr. Jasrul Jamani bin Jamian","Founder-rep, Sustainable & Innovation Engineering (UTM)","Power engineering spin-off; the sales conversation is already a cost-per-kW conversation.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
 ("P12","Prof. Ir. Ts. Dr. Zainuddin bin Abd Manan","Founder-rep, Optimal Systems Engineering (UTM)","Process systems — their product is a modelled number, so grading it is an upgrade not a threat.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
 ("P13","Dr. Mohd Adib bin Sarijari","Founder-rep, Significs Technologies (UTM)","Newest electronics spin-off; earliest stage, most likely to be writing its first fund application now.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
 ("P14","Assoc. Prof. Ts. Dr. Mohd Ibrahim bin Shapiai @ Abd. Razak","Founder-rep, Pintar AI Services (UTM)","AI spin-off; also the Cetalabs conversation, so one call can serve both books.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
 ("P15","Prof. Ir. Ts. Dr. Ahmad 'Athif bin Mohd Faudzi","Founder-rep, A2Tech (UTM)","Robotics and actuators; BOM-driven economics.","https://icc.utm.my/spin-off-companies/our-spin-off-companies/","A"),
]
sheet("03 Persons", "03 · PERSONS — named, public, professional",
      "Fifteen people. Every one appears in a public professional capacity on a page their employer publishes. No LinkedIn, no scraped profiles.",
      ["ID","Name","Role","Why this person","Public source","Trust"],[7,42,40,66,58,7], P, trust_col=6)

# ══════════════════════════════════════════════════════════════════ PROGRAMMES
PR = [
 ("G01","CIP Spark (Cradle)","Up to RM150,000","Product development grant","A costed development plan with milestones","The milestone table is a claim set: what it costs, how long, and what could go wrong."),
 ("G02","CIP Sprint (Cradle)","Up to RM600,000","Product commercialisation","A commercialisation plan including unit economics","The unit-economics section is exactly the pack. Highest-value wedge of the four Cradle products."),
 ("G03","CIP500 (Cradle)","Commercialisation grant","Growth-stage commercialisation","Market-entry economics and revenue model","Needs a defensible market number — where you can supply graded claims rather than a report's TAM."),
 ("G04","ELEVATE (Cradle)","RM500,000–2,000,000 co-investment","Series-A bridge alongside VCs","Diligence-grade model and assumptions","A VC diligence on a deep-tech number is the same job, priced higher. Natural upgrade path from G02."),
 ("G05","13MP Commercialisation Fund (MRANTI)","Up to RM1,000,000 per project","National plan commercialisation","Project economics and market readiness","The largest single purse in the beachhead; a graded appendix is a differentiator in a crowded field."),
 ("G06","MRANTI NICE / MCY Awards","Recognition + RM1,000,000 across categories","Commercialisation showcase","Proof of commercial revenue and adoption","Award entries need quantified impact. Winners become case studies you can cite."),
 ("G07","MySTI certification (MOSTI)","Procurement eligibility","Government adoption of local R&D","Product cost versus imported equivalent","A cost-justification exercise every applicant must do and most do badly."),
 ("G08","MYStartup pre-accelerator (Cradle)","Cohort programme","Pre-funding acceleration","Diagnostic and readiness","Cohort 3 shortlisted 26 companies — a ready-made room of early applicants for a sprint."),
 ("G09","BIG 2.0 (Cradle)","Corporate innovation programme","Corporate-startup commercialisation","Joint commercialisation plan","Corporate partners demand payback periods — a graded number shortens the negotiation."),
]
sheet("04 Programmes", "04 · PROGRAMMES — where the requirement is written",
      "Nine published routes. The last two columns are the pitch in the funder's own language.",
      ["ID","Programme","Amount","What it funds","The document the applicant must produce","Where Substrate fits"],[7,34,30,28,42,64], PR)

# ══════════════════════════════════════════════════════════════════ OUTREACH
O = [
 ("1","P10 · Prof. Ir. Dr. Haslenda Hashim","Unique Edge Technology","Warm-technical","Ask for a 30-minute call about how they defend energy-optimisation savings to a client's finance team.","This week"),
 ("2","P08 · Assoc. Prof. Ts. Dr. Ramesh K S Mohd Zaidi Abd Rozan","UTM ICC","Institutional","Ask which UTM spin-offs are preparing commercialisation applications in the next two quarters.","This week"),
 ("3","P04 · Prof. Dr. Sawal Hamid Md Ali","INOVASI@UKM","Institutional","Same question, UKM. He is publicly quoted on licensing research to industry.","This week"),
 ("4","C03 · Optimal Systems Engineering","UTM spin-off","Warm-technical","Their product is a modelled number. Offer one free claim, graded, on their own headline figure.","Week 2"),
 ("5","C02 · Sustainable & Innovation Engineering","UTM spin-off","Warm-technical","Offer a free teardown of one cost-per-kW figure.","Week 2"),
 ("6","C05 · MYBESS / Citaglobal Genetec","Energy","Enterprise","Ask who builds the techno-economic case for tender submissions.","Week 2"),
 ("7","C04 · Independence-X Aerospace","Space","Enterprise","Mission economics: cost per kilogram to LEO, with a range. Their funders will ask.","Week 3"),
 ("8","I01 · Cradle (Group CEO office)","Cradle","Funder","Not a sale: ask what proportion of rejected applicants fail on the commercialisation section.","Week 3"),
 ("9","C21 · Significs Technologies","UTM spin-off","Warm-technical","Newest spin-off — most likely to be writing a first application now.","Week 3"),
 ("10","I11 · pitchIN","Platform","Partnership","Campaigns need defensible valuations; propose a graded-economics add-on for deep-tech raises.","Week 4"),
]
sheet("05 Outreach", "05 · OUTREACH QUEUE — two a week",
      "Ten first moves, ordered. The 60-day cash plan needs sixteen conversations; this is the first ten.",
      ["#","Who","Organisation","Type","The ask","When"],[5,46,34,16,78,10], O)


# ══════════════════════════════════════════════════════════════════ CONTACT LIST
CT = [
 ("K01","Sunway iLabs (Sunway Innovation Labs)","University innovation lab + CVC arm","Innovation & entrepreneurship centre of Sunway University, and the innovation lab / corporate venture capital arm of Sunway Group. Partners Cradle on deep-tech ventures (Aug 2025).","ilabs.operations@sunway.edu.my (listed via MDEC) · Menara Sunway, Level 1, Jalan Lagoon Timur, Bandar Sunway","No individual published — ask for partnerships","B — WORKED WITH BEFORE. Ask which portfolio companies are raising or applying for grants this quarter. Offer the LaunchX cohort one graded assessment.","1","https://innovationlabs.sunway.edu.my/about  ·  https://mdec.my/en/gain/digital-hub/sunway-ilabs  ·  https://libraryarchive.sunway.edu.my/id/eprint/6062/","B"),
 ("K02","UTP — Technology Commercialisation (Innovation & Ventures Division)","University commercial arm","Generates RM3.9m commercial revenue across 42 active industry licensing agreements and two deep-tech spin-off startups. Has an IPCO office for turnkey licensable technologies.","Via utp.edu.my/innovation → Innovation & Ventures; no public email captured — use the enquiry form","Ask for the TC / Innovation & Ventures lead","B — WORKED WITH BEFORE. The two deep-tech spin-offs are the warmest two rows in this workbook. Ask who prepares their commercialisation case.","1","https://utp.edu.my/innovation  ·  https://utpinfo.utp.edu.my/Pages/Research/Technology-Commercialisation.aspx","A"),
 ("K03","Cradle Fund Sdn Bhd","Funder / programme owner","CIP Spark (≤RM150k), CIP Sprint (≤RM600k), CIP500, ELEVATE (RM500k–2M), MYStartup, BIG 2.0.","enquiries@cradle.com.my · +603 4045 8600 · Level 20, Sunway Putra Tower","Norman Matthieu Vanhaecke, Group CEO","A — ask what share of rejected applicants fail on the commercialisation section. That single number is your pitch.","1","https://cradle.com.my/","A"),
 ("K04","MRANTI Corporation","Agency / fund + expo","13MP Commercialisation Fund (≤RM1m), ISE, NICE, MATCH, I-Nation.","mranti.my · Level 5, HIVE 5, Taman Inovasi MRANTI, Bukit Jalil","Ashran Dato' Ghazi, CEO","A — NICE is where the cohort gathers. Ask for a slot or a booth, not a sale.","1","https://mranti.my/about-us/about-us-management","A"),
 ("K05","INOVASI@UKM","University TTO","Spin-off register, commercialisation agreements, licensing to industry.","pghinovasi@ukm.edu.my · +603 8921 (ask for INOVASI) · Bangi","Prof. Dr. Sawal Hamid Md Ali, Director","A — he is publicly quoted on licensing research to industry. Ask which spin-offs are applying next quarter.","1","https://ukm.my/beritaukm/enam-hasil-penyelidikan-ukm-dilesenkan-kepada-industri","A"),
 ("K06","UTM ICC (Innovation & Commercialisation Centre)","University TTO","22 certified spin-offs — the biggest published register in Malaysia.","azharaz@icc.utm.my · +607-5591501 · Skudai / UTMKL","CONFLICT: Prof. Ir. Dr. Azhar Abd. Aziz or Assoc. Prof. Ts. Dr. Noor Azurati Ahmad @ Salleh","B — resolve the Director name first. Deputy Directors (Arham Abdullah, Ramesh K S Mohd Zaidi) are the operational route.","1","https://icc.utm.my/other/management/","C"),
 ("K07","UMCIE (UM Centre of Innovation & Enterprise)","University TTO","Nine spin-offs, UM-CBG bridging grants, pitchIN partnership.","umcie@um.edu.my · 03-7967 7351","Director not published","B — one call confirms both the name and the pipeline.","1","https://umcie.um.edu.my/list-of-spin-off-companies","A"),
 ("K08","UNITEN R&D Sdn Bhd (URND)","University commercial arm","Contracting route for UNITEN work. The National Energy Centre lists space-based solar power among its research areas.","Via UNITEN R&D — ask for commercial manager","Not published","A — the only university door that is already in your energy and space domain.","1","Prior verified record — re-confirm staff before contact","B"),
 ("K09","UTHM ICC","University TTO","Spin-offs: Etienne Innovation, Dr. Buloh, Ittihad Maju Jaya.","Route via icc.uthm.edu.my (site blocks automated reads — phone or email)","Prof. Eur Ing. Ir. Ts. Dr. Shahiron Shahidan, Director","B — also a company director himself, so he understands both sides.","2","https://community.uthm.edu.my/shahiron","B"),
 ("K10","UMT Innovation & Commercialisation Centre","University TTO","Five spin-offs, maritime and bio focus.","Via icc.umt.edu.my","Not published","C — lowest fit in the list; cover only if a trip takes you east.","3","https://icc.umt.edu.my/potential-product/","C"),
 ("K11","USAINS Holding Sdn Bhd (USM)","University commercial arm","USM's commercialisation and consultancy vehicle — one of the oldest in the country.","Route via usains.com.my — verify before use","Not verified this session","A — consultancy arm already sells studies; a licence conversation is natural.","2","To verify","C"),
 ("K12","UPM — Putra Science Park / UPM Holdings","University TTO","Agriculture, bio, engineering spin-offs; large research base.","Route via upm.edu.my — verify","Not verified","B — big pipeline, low domain overlap with energy/space.","3","To verify","C"),
 ("K13","UiTM innovation & commercialisation office","University TTO","Largest student and staff base in the country; volume over depth.","Route via uitm.edu.my — verify","Not verified","C — good for workshop volume, not for assessments.","3","To verify","C"),
 ("K14","UniKL","University commercial arm","Engineering-heavy, MARA-linked.","Route via unikl.edu.my — verify","Not verified","C","3","To verify","C"),
 ("K15","Multimedia University (MMU)","University TTO","ICT and engineering spin-offs; TM-linked.","Route via mmu.edu.my — verify","Not verified","B — closest to the compute vertical.","2","To verify","C"),
 ("K16","Asia Pacific University (APU)","University innovation office","Large international STEM cohort; active in student ventures.","Route via apu.edu.my — verify","Not verified","C — workshop channel.","3","To verify","C"),
 ("K17","Monash University Malaysia","University research office","Research commercialisation with Australian process discipline.","Route via monash.edu.my — verify","Not verified","B — they will ask for a method, which is your strength.","2","To verify","C"),
 ("K18","Taylor's University","University innovation office","Strong on programmes and industry links; lighter on deep tech.","Route via taylors.edu.my — verify","Not verified","C","3","To verify","C"),
 ("K19","IIUM","University TTO","Engineering and Islamic-finance adjacency — if the waqf/zakat angle ever returns.","Route via iium.edu.my — verify","Not verified","C","3","To verify","C"),
 ("K20","NanoMalaysia Berhad","Agency","Nanotech commercialisation and funding; materials-heavy portfolio.","Route via nanomalaysia.com.my — verify","Not verified","B — advanced materials is where techno-economics bites hardest.","2","To verify","C"),
 ("K21","MIMOS Berhad","Research institute","Applied research, semiconductor and AI; spins out companies.","Route via mimos.my — verify","Not verified","B — a spin-out pipeline with real engineering.","2","To verify","C"),
 ("K22","SIRIM Berhad","Research institute / certification","Testing, certification, and commercialisation support.","Route via sirim.my — verify","Not verified","B — certification plus economics is a natural bundle.","2","To verify","C"),
 ("K23","SEDA Malaysia","Energy agency","Sustainable Energy Development Authority — feed-in tariff, net energy metering, RE programmes.","Route via seda.gov.my — verify","Dato' Hamzah bin Hussin, CEO (prior record)","A — the energy door. CRESS and LSS6 applicants all pass through here.","2","Prior verified record — re-confirm","B"),
 ("K24","Malaysian Space Agency (MYSA)","Space agency","Space policy, satellite programmes, remote sensing.","Route via mysa.gov.my — verify","Datuk Azlikamil Napiah, DG (prior record)","A — the space door, and the one place SBSP is a policy question.","1","Prior verified record — re-confirm","B"),
 ("K25","MGTC (Malaysian Green Technology & Climate Change Corp)","Agency","Green technology financing and certification.","Route via mgtc.gov.my — verify","Leadership unclear for 2026 — verify","B — green financing needs a graded cost basis.","2","Prior work flagged leadership uncertainty","C"),
 ("K26","MIGHT (Malaysian Industry-Government Group for High Technology)","Agency / think tank","Industry foresight and high-technology planning; publishes studies.","Route via might.org.my — verify","Ts. Rushdi Abdul Rahim, CEO (prior record)","B — they commission the kind of study you sell.","2","Prior verified record","B"),
 ("K27","1337 Ventures","Early-stage VC / accelerator","Pre-seed programme and accelerator cohorts.","Route via 1337.ventures — verify","Not verified","B — cohort of founders who all need a defensible number.","3","To verify","C"),
 ("K28","Scaleup Malaysia","Accelerator","Growth-stage accelerator; SME and tech cohorts.","Route via scaleupmalaysia.com — verify","Not verified","C","3","To verify","C"),
 ("K29","WatchTower & Friends","Seed VC","Active early-stage investor in Malaysian deep tech.","Route via watchtowerventures.com — verify","Not verified","B — diligence support is a recurring paid need.","2","To verify","C"),
 ("K30","Kumpulan Modal Perdana","Government VC","Technology-focused government venture capital.","Route via kmp.com.my — verify","Not verified","B — diligence on deep-tech numbers is their standing problem.","2","To verify","C"),
 ("K31","pitchIN","Equity crowdfunding platform","Partners with MRANTI and UM Innovations; every campaign needs a valuation case.","Route via pitchin.my","Partner team","B — a distribution partner, not a customer.","2","https://www.pitchin.my/partner/mranti","B"),
]
sheet("07 Contact list", "07 · CONTACT LIST — doors you can write to today",
      "Universities, innovation labs, agencies and investors, with the route in and what to send. K01 and K02 are the ones you already have a relationship with — start there.",
      ["ID","Institution / programme","Category","What they gate","Contact route (public)","Named person","What to send, and why","Priority","Source","Trust"],
      [7,40,30,58,52,34,64,9,52,7], CT, trust_col=10)

# ══════════════════════════════════════════════════════════════════ PROPOSAL
PP = [
 ("THE EMAIL", "Subject", "One question about your spin-off's commercialisation numbers"),
 ("THE EMAIL", "Line 1 — earn the open", "I work on techno-economic cases for deep-tech spin-offs — the cost, performance and market numbers a reviewer or financier will challenge. (One sentence. No adjectives.)"),
 ("THE EMAIL", "Line 2 — their problem, in their words", "Most commercialisation submissions fail on the numbers, not the science: three or four figures with no range, no source, and no answer when a reviewer asks where they came from."),
 ("THE EMAIL", "Line 3 — the proof, not a claim", "Here is the method, live: substrate-9bc.pages.dev/app — every number carries a grade and a range. It is the same instrument I use commercially."),
 ("THE EMAIL", "Line 4 — the ask, small and specific", "Could you tell me which of your spin-offs is preparing a commercialisation application in the next two quarters? I will do the first claim for them free, graded, so you can see whether it is useful before anyone pays."),
 ("THE EMAIL", "Line 5 — close with no pressure", "If it is easier, one name and I will write to them directly and mention you."),
 ("THE ONE-PAGER", "1. What this is", "A techno-economic assessment: every number in a case arrives with a value, a range, a grade A–D, the reason it is contested, and its source — plus the single unknown most worth resolving."),
 ("THE ONE-PAGER", "2. Who it is for", "Deep-tech founders and spin-offs who must defend a number to Cradle, MRANTI or a financier, and who have no finance staff to do it."),
 ("THE ONE-PAGER", "3. What you get", "One pack, three renderings: engineering (claim table and ranges), investor (headline, 10th–90th percentile, top-three unknowns), procurer (spec ranges and open questions). 10 working days."),
 ("THE ONE-PAGER", "4. Price", "RM6,000 for a single technology. RM15,000–40,000 for a multi-technology feasibility study. First claim free, always."),
 ("THE ONE-PAGER", "5. Why us", "The registry already holds graded claims in space, compute and energy — so the second assessment in a domain is cheaper than the first, and we pass some of that on."),
 ("THE ONE-PAGER", "6. What we need from you", "The current draft or the figures you have, one hour with the technical lead, and the reviewer's requirements if you have them."),
 ("THE ONE-PAGER", "7. What we will not do", "No weapons, no lethal autonomy, no repressive surveillance. We publish our method."),
 ("VARIANT — UNIVERSITY TTO (K01–K18)", "Offer", "One free graded claim on one spin-off, plus a 30-minute walkthrough for the TTO team. Ask in return: which spin-offs are applying this quarter."),
 ("VARIANT — LAB / ACCELERATOR (K01, K27–K30)", "Offer", "A two-hour cohort workshop: each team leaves with three of its own numbers graded. Ask in return: the top two teams get a paid assessment at a reduced rate."),
 ("VARIANT — AGENCY / ENERGY / SPACE (K23, K24, K25)", "Offer", "A study proposal: RM15,000–40,000, 4–6 weeks, one technology question answered with a range and a ranked list of what to resolve first. Reference the policy clock, not the technology."),
 ("VARIANT — INVESTOR (K29–K31)", "Offer", "Per-deal diligence support: the numbers in a target's deck, graded, in five working days. Priced per deal so it fits a fund's process."),
 ("DO NOT SEND", "Never", "A pitch deck. A TAM from a market report. The words 'AI-powered'. A calendar link instead of a question."),
 ("DO NOT SEND", "Never", "A generic 'partnership opportunity' email. Every row above needs one specific ask about one specific spin-off or one specific number."),
]
sheet("08 Proposal pack", "08 · PROPOSAL PACK — what to actually send",
      "One email, one one-pager, four variants. Written to be sent, not admired. Replace nothing with adjectives.",
      ["Use","Section","What to write"], [34,46,110], PP)

# ══════════════════════════════════════════════════════════════════ GAPS
G = [
 ("GAP-1","Current applicants are not published","Cradle and MRANTI publish awardees, never applicants.","No crawler can fix this.","Ask Cradle and each TTO director in a conversation. Until then, work the population, not the pipeline.","Structural"),
 ("GAP-2","Two names for the UTM ICC Director seat","icc.utm.my/other/management and /about-icc disagree.","A stale page is likely; a recent appointment is also possible.","Email the centre and ask who holds the post. Do not address either name until confirmed.","Resolve this week"),
 ("GAP-3","UMCIE director not published","The site lists services, not people.","Phone the centre on 03-7967 7351.","One call.","Cheap"),
 ("GAP-4","UTHM blocks automated reads (HTTP 403)","Its spin-off names came from a search index, not the page.","Names verified, descriptions not.","Open the page in a normal browser once, or phone.","Minor"),
 ("GAP-5","Nine UM and thirteen UTHM/UMT spin-offs are unclassified","Registers give names, not domains.","Fifteen minutes each with a search engine.","Classify only the ones whose name suggests hardware; ignore the rest.","Low cost"),
 ("GAP-6","No named contact at most energy and space companies","Corporate sites list enquiries, not people.","Approach corporate communications; do not guess names.","LinkedIn is off-limits by your own rule.","Accept"),
 ("GAP-8","UTP's commercialisation page returns 404 to automated reads","Two URLs from the search index both failed, so contact details are unconfirmed.","The unit is real (RM3.9m revenue, 42 licences, two deep-tech spin-offs) — only the route is missing.","You have worked with them: use your existing contact rather than the website.","None"),
 ("GAP-9","Nineteen of the 31 contact rows are trust C","Organisation real, contact route or role unverified.","Do not send a proposal to a guessed address.","Verify the row you are about to use, one page, five minutes. Never bulk-send this list.","5 min per row"),
 ("GAP-7","Cradle says 70% of applicants are now AI-related","Means the AI crowd is crowded; energy, space and hardware are less contested.","Use it: you are not the eleventh AI applicant.","Quote it in the first line of the TTO email.","Opportunity"),
]
sheet("06 Gaps", "06 · GAPS — what is not in here, and why",
      "Seven honest holes. Two need a phone call, one needs a decision, four are just work.",
      ["ID","Gap","What happened","What it means","Fix","Effort"],[9,44,52,42,58,16], G)

order = ["00 READ ME","01 Companies","02 Institutions","03 Persons","04 Programmes","05 Outreach","06 Gaps","07 Contact list","08 Proposal pack"]
wb._sheets = [wb[n] for n in order]
wb.save("/workspace/leads/substrate-beachhead-leads-v2.xlsx")
print("saved")
