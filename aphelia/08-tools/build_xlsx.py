import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

NAVY = "1F3864"; BLUE = "2E5C8A"; LIGHT = "EAF0F7"; AMBER = "FFF2CC"; GREEN = "E2EFDA"; GREY = "F2F2F2"
HDR_FONT = Font(bold=True, color="FFFFFF", size=10)
HDR_FILL = PatternFill("solid", fgColor=BLUE)
TITLE_FONT = Font(bold=True, size=14, color=NAVY)
SUB_FONT = Font(italic=True, size=9, color="595959")
BODY = Font(size=9)
WRAP = Alignment(wrap_text=True, vertical="top")
THIN = Border(*[Side(style="thin", color="BFBFBF")]*4)

wb = openpyxl.Workbook()

def style_sheet(ws, headers, widths, rows, note=None, freeze="A3"):
    ws["A1"] = note or ""
    ws["A1"].font = SUB_FONT
    ws["A1"].alignment = Alignment(wrap_text=True, vertical="center")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
    ws.row_dimensions[1].height = 30
    for i, h in enumerate(headers, 1):
        c = ws.cell(row=2, column=i, value=h)
        c.font = HDR_FONT; c.fill = HDR_FILL; c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    ws.row_dimensions[2].height = 34
    for r, row in enumerate(rows, 3):
        for i, v in enumerate(row, 1):
            c = ws.cell(row=r, column=i, value=v)
            c.font = BODY; c.alignment = WRAP; c.border = THIN
        if r % 2 == 0:
            for i in range(1, len(headers)+1):
                ws.cell(row=r, column=i).fill = PatternFill("solid", fgColor=GREY)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = freeze
    ws.auto_filter.ref = f"A2:{get_column_letter(len(headers))}{len(rows)+2}"

# ---------------- Sheet 1: How to use ----------------
ws = wb.active
ws.title = "1. How to use"
ws.column_dimensions["A"].width = 3
ws.column_dimensions["B"].width = 30
ws.column_dimensions["C"].width = 108

def block(ws, r, label, text, fill=None, bold_label=True):
    a = ws.cell(row=r, column=2, value=label)
    a.font = Font(bold=bold_label, size=9, color=NAVY)
    a.alignment = Alignment(wrap_text=True, vertical="top")
    b = ws.cell(row=r, column=3, value=text)
    b.font = BODY; b.alignment = Alignment(wrap_text=True, vertical="top")
    if fill:
        for c in (a, b):
            c.fill = PatternFill("solid", fgColor=fill)
    ws.row_dimensions[r].height = max(15, 12 * (len(text) // 105 + 1) + 4)

ws["B1"] = "Aphelia — External advisor candidate workbook"
ws["B1"].font = TITLE_FONT
ws["B2"] = "Compiled 6 Dec 2026 from public sources only. No LinkedIn automation, no data brokers, no scraped contact details. Every named person appears because their own organisation or a published byline names them; each row carries its source URL."
ws["B2"].font = SUB_FONT
ws["B2"].alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells("B2:C2"); ws.row_dimensions[2].height = 42

rows = [
 ("READ THIS FIRST", "There are two very different kinds of row in this workbook, and confusing them wastes months.", AMBER),
 ("", "SHEET 2 'Bench candidates' = people who could actually be ENGAGED as an advisor or subcontractor. Short list. Hand-verified.", None),
 ("", "SHEET 3 'Access points'   = senior people at target organisations. These are BUYERS, PARTNERS or REGULATORS. Do not try to hire them; approach them as a supplier or partner.", None),
 ("", "SHEET 5 'Unlisted S1 market' = the honest gap. The best advisor candidates are deliberately NOT in this workbook, because they have no public footprint. That sheet tells you how to find them.", None),
 ("THE UNCOMFORTABLE FINDING", "The people who are easy to find on the open web are rarely the people you can hire. Anyone with a big public profile is either still employed by a GLC (and conflicted), too senior to take a fixed-fee study, or selling self-promotion. The sharpest S1 candidates are mid-career ex-TNB / ex-PETRONAS / losing-LSS6-bidder commercial leads with almost no searchable presence. Warm introduction is the only reliable route, and sheet 5 is built around that.", GREEN),
 ("", "Consequence: do not treat sheet 2 as your pipeline. Treat it as (a) the subcontractors you can genuinely buy hours from today, and (b) proof of how thin the public pool is.", None),
 ("CONFIDENCE KEY", "High = named on the organisation's own page, an official document or a byline. Medium = named in reputable news or a conference listing only. Verify title before first contact; these pages go stale.", None),
 ("FEET / REACH", "Feet = can execute in Malaysia (CRESS, TNB interconnection, ST/PETRA process, closed a PPA or project financing). Reach = can originate outside Malaysia (ASEAN or Gulf). H / M / L.", None),
 ("PRODUCT CODES", "X1 firm-power / CRESS study · X2 SBSP pre-feasibility & investment case · X3 state energy-data paper · X4 scouting & diligence · X5 tender front-end · X6 offshore/remote asset power pilot · X7 advisory seat. See 02-product-catalogue.md.", None),
 ("ENGAGEMENT SHAPES", "F = fixed-fee product · S = subcontract (capped hours) · R = reverse secondment (days/week) · A = advisory seat · P = partnership (not an engagement) · B = buyer/access only.", None),
 ("THE 8-TEST SCREEN", "Columns 'Deals named', 'Regulatory', 'Reach proof', 'Independent', 'Available', 'Commercial fit', 'IP hygiene', 'Chemistry' are left blank on purpose. Score each 0-2 in a live conversation. Below 11/16 = no, however impressive the person is.", None),
 ("RULE THAT DOES NOT MOVE", "Never assemble a background file on someone before you have spoken to them. The first contact is a conversation about a role. Personal data you do collect is business-contact only, kept under 90 days, and deleted on request (PDPA 2010).", AMBER),
 ("WHAT TO DO THIS WEEK", "1) Send sheet 2 rows B01-B07 a short subcontract enquiry - they are buyable today. 2) Run the 8-10 warm-intro question in sheet 5 to generate real S1 names. 3) Send the four highest-value access points a one-page capability note. Nothing else.", GREEN),
]
r = 4
for label, text, fill in rows:
    block(ws, r, label, text, fill)
    r += 1

# ---------------- Sheet 2: Bench candidates ----------------
ws2 = wb.create_sheet("2. Bench candidates")
h2 = ["ID","Name","Current role","Organisation","Pool","Feet","Reach","Core capability (publicly evidenced)","Why relevant to Aphelia","Products","Engagement shape","Approach route","Public source (verify before contact)","Confidence","Conflict flags","Deals named (0-2)","Regulatory (0-2)","Reach proof (0-2)","Independent (0-2)","Available (0-2)","Commercial fit (0-2)","IP hygiene (0-2)","Chemistry (0-2)","TOTAL /16"]
rows2 = [
 ["B01","Richard Khoo","Partner, Energy Practice","Skrine (Advocates & Solicitors)","E - Law","H","L","Named CRESS contact on Skrine's published CRESS Acceleration Package alert (Sep 2026); energy practice partner","Can settle exactly what the System Access Charge covers and what a firm-supply BESC must contain - the highest-value 10 hours we can buy right now","X1, X2 (legal layer)","S - capped hours","Direct, via the CRESS contact named in the firm's own alert","skrine.com/insights/alerts/september-2026/enhancement-of-malaysia-s-cress-framework-and-intr","High","Law firm may act for LSS6 bidders or competitors - conflict check first","","","","","","","",""],
 ["B02","Rachel Chiah","Partner, Energy Practice","Skrine","E - Law","H","L","Named CRESS contact alongside Richard Khoo on the same published alert","Second CRESS opinion; useful if Khoo is conflicted on a specific client","X1, X2 (legal layer)","S - capped hours","Direct","skrine.com (same alert)","High","As B01","","","","","","","",""],
 ["B03","Lim Siaw Wan","Partner; Head of Projects & Infrastructure","Christopher & Lee Ong (Rajah & Tann Asia)","E - Law","H","M","Public profile covers data-centre projects, power projects, RE (solar, biomass, hydro) and infrastructure; named contact on the firm's LSS6 viewpoint","The exact combination we need - has done BOTH data-centre and power transactions in Malaysia, and sits inside a regional network","X1, X3, X5","S - capped hours","Direct; also the named LSS6 contact on rajahtannasia.com","christopherleeong.com/partners/lim-siaw-wan","High","Acting for LSS6 bidders is likely - conflict check","","","","","","","",""],
 ["B04","Chris Tan","Partner","Christopher & Lee Ong (Rajah & Tann Asia)","E - Law","H","H","Public profile: advised a Middle East state-owned renewable energy company on establishing an RE business in Malaysia, incl. entity and structuring issues","STAR ROW. The rare single person with Gulf reach AND Malaysian execution - the closest public analogue to the Gulf seat. Reached as a firm, not as a lone advisor","X1, X2 (export), X4","S then F","Direct","christopherleeong.com/partners/chris-tan","High","Gulf client relationships may create a conflict on specific counterparties","","","","","","","",""],
 ["B05","Jack Chor","Partner","Christopher & Lee Ong (Rajah & Tann Asia)","E - Law","H","M","Public profile: development and financing of numerous RE projects in Malaysia - utility-scale, grid-connected and C&I; named LSS6 contact","Bankability and offtake structure - the difference between a study and a financeable study","X1, X2, X5","S - capped hours","Direct","christopherleeong.com/partners/jack-chor","High","As B03","","","","","","","",""],
 ["B06","Shemane Chan","Partner","Christopher & Lee Ong (Rajah & Tann Asia)","E - Law","M","H","Public profile: acted for an international contractor on EPC, installation, testing and commissioning of a submarine HV cable for the import of renewable energy into Singapore","Cross-border power export in legal form - the ASEAN expansion route, which almost nobody in Malaysia has actually done","X1 (export), X3","S - capped hours","Direct","christopherleeong.com/partners/shemane-chan","High","-","","","","","","","",""],
 ["B07","Jennifer Lee","Head of Banking & Finance; Head of Projects & Infrastructure","Christopher & Lee Ong (Rajah & Tann Asia)","E - Law","M","M","Listed on the firm's partner page as head of both Banking & Finance and Projects & Infrastructure for Malaysia","Financier's-eye review of the investment case when X2 goes to a lender or DFI","X2","S - capped hours","Direct","christopherleeong.com/our-partners","High","-","","","","","","","",""],
 ["B08","Dato' Dr. Sean Seah","Chairman, SpaceTech Malaysia Association; Vice-President, MASIC","SpaceTech Malaysia Association / MASIC","G - Space/assoc","M","L","Conference-listed as Chairman of SpaceTech Malaysia Association, VP of MASIC, and advisor / former chairman of a national body","Opens the space-industry network and gives national-positioning credibility to X2 and X4; association leaders are often genuinely available","X2, X4","A - advisor / validator","Via the association or a conference approach - not cold email","idecs.com.my/speaker/dato-dr-sean-seah","Medium","Association role may limit commercial advice; verify current titles","","","","","","","",""],
 ["B09","Dr. Norilmi Amilia Ismail","Assistant Secretary, MASIC","MASIC / academia","G - Space/academic","M","L","Conference-listed as MASIC assistant secretary; academic-entrepreneur working on technology for underserved communities","Academic co-applicant to strengthen non-dilutive grant bids (P3); light technical review of X2","X2 (technical), P3 grants","S - project basis","Via MASIC","idecs.com.my/speaker/dr-norilmi-amilia-ismail","Medium","Academic institution may have its own IP/consulting rules","","","","","","","",""],
]
w2 = [6,20,26,26,13,7,7,46,44,14,16,30,34,10,30,9,10,10,10,10,11,10,10,9]
style_sheet(ws2, h2, w2, rows2,
  note="BENCH CANDIDATES - people who could be engaged as an advisor or subcontractor. Seven of nine are lawyers, and that is not an accident: law firms publish their energy experts by name, so they are the only high-quality Malaysian energy expertise that is genuinely visible. Score the 8 tests in a live conversation; below 11/16 is a no. These rows answer 'who can we BUY hours from today', not 'who is our S1 hire' - see sheet 5 for that.")

# ---------------- Sheet 3: Access points ----------------
ws3 = wb.create_sheet("3. Access points")
h3 = ["ID","Name","Role","Organisation","Org type","Pool","Feet","Reach","What they control / why they matter","The specific ask","Products","Engagement shape","Approach route","Public source","Confidence"]
rows3 = [
 ["A01","Sushil Purohit","Group Chief Executive Officer & Managing Director","Gentari","Clean energy (PETRONAS)","B","H","M","Gentari reports 9.1 GW combined RE+storage globally but only ~257 MW in Malaysia - a huge gap they are under pressure to close","Firming partner for their Malaysian pipeline; co-bid rather than sell to them","X1, X2, P1","P - partnership","Vendor/partner channel via Gentari corporate; industry events","gentari.com/about/our-leaders","High"],
 ["A02","Bernard Esselinckx","Chief Renewables Officer (from 1 Aug 2026)","Gentari","Clean energy (PETRONAS)","B","H","M","Owns the renewables build-out across Asia Pacific; ex-ENGIE","The person who decides whether firming technology enters their pipeline","X1, X2","P - partnership","Via Gentari; conference circuits","gentari.com/insight/gentari-strengthens-leadership-team-with-new-chief-renewable-officer","High"],
 ["A03","Nick Wright","Chief Commercial Officer","Gentari","Clean energy (PETRONAS)","B","H","H","Commercial ownership of offtake and partnerships","Commercial framing of a firm-power pilot","X1","P - partnership","Via Gentari","gentari.com/insight/gentari-announces-chief-hydrogen-officer-and-chief-commercial-officer-appointments","High"],
 ["A04","M. Huzaini Ghazali","Chief Hydrogen Officer (from 1 Oct 2026)","Gentari","Clean energy (PETRONAS)","B","H","M","Long-duration firm clean energy portfolio","Adjacent route if hydrogen dominates their firm-power thinking","-","P - partnership","Via Gentari","gentari.com/insight (appointment notice)","Medium"],
 ["A05","Datuk Seri Asri bin Hamidon","Chairman","Energy Commission (Suruhanjaya Tenaga)","Regulator","A","H","L","Chairs the regulator that issued the CRESS guidelines and runs LSS6; appointed 1 Jan 2026","Not a sales target. Read their publications, attend their briefings, and never lobby improperly","-","B - access only","Public consultations, published statements, official briefings","st.gov.my/eng/details/aboutus/5","High"],
 ["A06","Puan Siti Safinah binti Salleh","Chief Executive Officer","Energy Commission (Suruhanjaya Tenaga)","Regulator","A","H","L","CEO of the Energy Commission; signatory of the CRESS guidelines (17 Nov 2026); appointed 1 Feb 2025","Credibility anchor: their documents are what our X1 must be consistent with","-","B - access only","As A05","st.gov.my/puan-siti-safinah-binti-salleh","High"],
 ["A07","Datuk Azlikamil Napiah","Director-General","MYSA (Malaysian Space Agency)","Agency (MOSTI)","G","M","L","Runs MYSA; publicly driving the National Space Policy 2030 (1% of the economy by 2030), MSE2030 and a 'space for all' agenda","Frame Aphelia as the niche high-value segment MYSA says Malaysia should pursue; route for P3 non-dilutive funding","X2, P3","B - access + grant channel","MYSA programmes, MSE2030 expert panels, MYSA Industry Open Day","mysa.gov.my/pengurusan/ ; thestar.com.my 29 Sep 2026","High"],
 ["A08","Ts. Rushdi Abdul Rahim","President & Chief Executive Officer","MIGHT (Malaysian Industry-Government Group for High Technology)","Think tank / convenor","G","M","M","Convenes industry-government technology programmes; has publicly discussed growing Malaysia's downstream space sector and low-altitude economy sandboxes","The convenor who can put us on a national programme agenda without us having to cold-call ministries","X2, X3, P3","B - access","MIGHT publications, events, and MIGHT-PNSB style state collaborations","might.org.my/ceos-feature/","High"],
 ["A09","Dato' Hamzah bin Hussin","Chief Executive Officer","SEDA Malaysia","Agency","C","H","L","Runs the Sustainable Energy Development Authority; publicly frames the national energy transition narrative","RE scheme credibility; possible co-convening of an X1 roundtable","X1, X3","B - access","SEDA events and summits","seda.gov.my/about-seda/management-team","High"],
 ["A10","Saiful Hakim bin Abdul Rahman","Chief Strategy Officer","SEDA Malaysia","Agency","C","H","L","Strategy lead; conference speaker on acceler ating the energy transition","Warm, technically literate door into SEDA","X1","B - access","SEDA events","seda.gov.my (SEDA announcements)","Medium"],
 ["A11","Dato' Kamarul Redzuan Muhamed","Group Chief Executive Officer","Uzma Berhad; President, MASIC","Space + energy (listed)","B/G","H","M","Runs Uzma, which has in-house satellite manufacturing (UZMA SAT-1 launched Jan 2025) and is President of MASIC","THE most important partner in the country for our in-orbit demo - build the bus with them, do not build our own","P4, X2","P - partnership","Corporate development; MASIC; DSA/MYAERO defence and aerospace events","uzmagroup.com ; masic.my/about/our-team","High"],
 ["A12","Yau Chyong Lim","Chief Operating Officer","MEASAT Global Berhad","Satellite operator","G","M","M","Publicly leading MEASAT's call for sovereign SpaceTech to be a national priority in the 2027 Budget, with a >RM10bn space revenue target by 2030","Their national agenda is our tailwind - and they are a potential hosted-payload or offtake partner","X2, X4, P4","P - partnership","Corporate; industry events","measat.com/about-us/leadership","High"],
 ["A13","Ganendra Selvaraj","Chief Commercial Officer","MEASAT Global Berhad","Satellite operator","G","M","M","Owns sales, customer engineering, business development and marketing","Commercial route into a payload partnership","P4","P - partnership","Corporate","measat.com/about-us/leadership","High"],
 ["A14","John Loke Kar Pun","Chief Technology Officer (appointed Apr 2026)","MEASAT Global Berhad","Satellite operator","G","M","L","Owns technology and IT; newly appointed, so likely building a technology agenda","Technical counterpart for a demonstration partnership","P4","P - partnership","Corporate","measat.com/about-us/leadership","High"],
 ["A15","Robin Khuda","Founder & Chief Executive Officer","AirTrunk","Data centres","F","H","H","AirTrunk has committed ~US$3bn to Malaysia and runs 700+ MW in Johor; publicly cites Malaysia's AI ambition as the reason","The demand-side name that makes an X1 study commercially serious","X1","B - buyer","Corporate; DCD events","forbes.com 30 Apr 2026; airtrunk.com","High"],
 ["A16","Pei Jet (PJ) Lim","Head of Malaysia","AirTrunk","Data centres","F","H","H","Country lead for AirTrunk Malaysia - owns the local power and water problem day to day","★ The single best X1 buyer conversation in the country: a named country head with a live firm-power problem","X1","B - buyer","Corporate; LinkedIn-free routes: conferences, mutual intro","airtrunk.com/airtrunk-appoints-head-of-malaysia/","High"],
 ["A17","Rangu Salgame","Chairman, CEO & Co-Founder","Princeton Digital Group (PDG)","Data centres","F","H","H","PDG has a 150MW Johor campus and closed a US$280m green loan for JH1 in Nov 2026 - they are actively financing green power","Green-financed DC growth = a buyer with a funder watching their firmness story","X1","B - buyer","Corporate; DCD events","princetondg.com/leadership/","High"],
 ["A18","Varoon Raghavan","Chief Operating Officer & Co-Founder","Princeton Digital Group (PDG)","Data centres","F","H","H","Operations ownership across PDG's pan-Asia footprint","Operational counterpart for a pilot","X1","B - buyer","Corporate","princetondg.com/leadership/","High"],
 ["A19","Ahmad Shahriman Mohd Shariff","Chief Executive Officer, Group Islamic Banking","CIMB Islamic","Islamic finance","D","M","H","Runs Group Islamic Banking at CIMB Islamic, named Islamic Bank of the Year Asia 2026","Gulf-reach substitute route: Islamic infrastructure finance for the SBSP investment case","X2 (export), X4","B - capital","Islamic finance conferences (IFN Asia etc.)","cimbislamic.com newsroom 2026","Medium (name spelling varies across sources)"],
 ["A20","Mohamad Yasin bin Abdullah","Group CEO, Islamic Banking & CEO","Maybank Islamic Berhad","Islamic finance","D","M","H","Leads the largest Islamic banking franchise in Malaysia","Capital-side diligence for X2; also a real green-financing channel","X2","B - capital","Corporate; Islamic finance events","maybank.com/islamic management committee","High"],
 ["A21","Raja Teh Maimunah Raja Abdul Aziz","Group Chief Executive Officer","Bank Islam Malaysia","Islamic finance","D","M","H","Group CEO of Bank Islam; speaker on the Islamic finance circuit","Third capital-side route, and often the most willing to innovate on structure","X2","B - capital","IFN Asia and similar forums","redmoneyevents.com IFN Asia 2026","Medium"],
 ["A22","Sharifuddin Md Zaini Al-Manaf","Chief Executive Officer","Boustech (Boustead)","Defence","-","M","L","Signed a 2026 MoU with Uzma Space & Defence and a partnership with MEASAT for the Malaysian Armed Forces","Defence-adjacent route for X6 and for a demo with sovereign intent","X6, P4","P - partnership","DSA 2026 follow-up; corporate","inovatif.com.my 28 Sep 2026","Medium"],
]
w3 = [6,22,26,26,17,8,7,7,50,42,13,16,32,34,12]
style_sheet(ws3, h3, w3, rows3,
  note="ACCESS POINTS - buyers, partners and regulators. These are NOT advisor candidates: do not try to hire them, and do not send them a consulting pitch. Approach as a supplier, partner or diligent reader of their publications. A01-A18 carry real 'feet'; A19-A21 are the Gulf-reach substitute route through Islamic infrastructure finance.")

# ---------------- Sheet 4: Institutions & routes ----------------
ws4 = wb.create_sheet("4. Institutions")
h4 = ["ID","Institution","Type","Feet","Reach","What it unlocks for Aphelia","Concrete next action","Entry route","Key datapoint from public sources","Source"]
rows4 = [
 ["I01","Energy Commission (Suruhanjaya Tenaga)","Regulator","H","L","CRESS framework, LSS6 administration, licences; the source of truth for everything X1 says","Read the CRESS guidelines (17 Nov 2026) and LSS6 RFP in full; align X1 to their language","Published documents; consultations; briefings","CRESS SAC: 25 sen firm / 45 sen non-firm initially, revised to 20 / 40 sen; review every 3 years capped at 15%; SAC principles to be improved from the 5th regulatory period in 2028","st.gov.my CRESS guidelines PDF (17 Nov 2026); skrine.com alert (22 Sep 2026)"],
 ["I02","PETRA (Ministry of Energy Transition and Water Transformation)","Ministry","H","L","Policy owner of NETR, LSS6 and the CRESS Acceleration Package","Nothing direct yet. Track CRESS Acceleration Package deadline: COD by 31 Dec 2028, no extensions","Public announcements only","CRESS Acceleration Package requires commercial operation no later than 31 Dec 2028; applications for extension will not be considered","skrine.com alert (22 Sep 2026)"],
 ["I03","UNITEN - National Energy Centre / IEPRe / ISE","University (TNB-owned)","M","L","★★ TNB's own university says its National Energy Centre explores 'hydrogen, SPACE-BASED SOLAR POWER, magma power, algae' - the only named Malaysian institution already researching SBSP","Request a research meeting and an academic co-applicant for P3. This is the cheapest credibility available in Malaysia","Research office / institute pages; MSE2030 panels","IEPRe established 2009 (energy policy and research); ISE established 2012, a Higher Institution Centre of Excellence; NEC spearheaded by TNB","tnb.com.my ESG stories (TNB-UNITEN National Energy Centre); uniten.edu.my research pages"],
 ["I04","MYSA (Malaysian Space Agency, under MOSTI)","Agency","M","L","MSE2030, National Space Policy 2030, convening, and the grant channel","Send a 2-page concept note; attend MYSA Industry Open Day and MSE2030 panels","MYSA programmes; open days","National Space Policy 2030 targets space activities contributing 1% of the national economy by 2030; MYSA publicly favours niche high-value segments","mysa.gov.my; thestar.com.my (29 Sep 2026); bernama"],
 ["I05","MASIC (Malaysia Space Industry Consortium)","Industry consortium","M","L","The space industry network; Uzma's group CEO is President","Attend; ask for introduction to the manufacturing members","Association events","Consortium leadership overlaps directly with Uzma (President) and SpaceTech Malaysia Association (VP)","masic.my/about/our-team; idecs.com.my speaker listings"],
 ["I06","MIGHT","Think tank / convenor","M","M","Puts technology propositions onto national programme agendas; has a downstream-space agenda and has partnered state investment arms (e.g. PNSB Selangor)","Explore a state-level collaboration, which is how MIGHT actually operates","MIGHT publications and events","MIGHT has publicly discussed growing Malaysia's downstream space sector and ran a low-altitude economy mini sandbox","might.org.my; bernamabiz; bernama"],
 ["I07","SEDA Malaysia","Agency","H","L","RE scheme credibility and convening power for an X1 roundtable","Invite to co-convene one roundtable; do not pitch","SEDA events","CEO publicly frames energy transition as a national competitiveness issue","seda.gov.my"],
 ["I08","Uzma Berhad / Uzma Space & Defence","Listed company (energy + space)","H","M","Satellite manufacturing partner for P4; UZMA SAT-1 launched Jan 2025; 9M FY2026 revenue up 79% to RM914.4m","Partnership conversation about the demonstration bus - the single most important partner in the country","Corporate development; DSA/MYAERO","Uzma has in-house satellite manufacturing across analytics, data sales and manufacturing; MoU with Boustead and ASELSAN signed at DSA 2026","uzmagroup.com; bernama; theedgemalaysia.com"],
 ["I09","MEASAT Global Berhad","Satellite operator","M","M","Hosted payload / offtake partner; publicly lobbying for sovereign SpaceTech in Budget 2027","Position Aphelia inside their national-agenda narrative","Corporate; industry events","MEASAT wants SpaceTech as a national investment priority and targets space industry revenue beyond RM10bn by 2030","measat.com; nst.com.my (23 Sep 2026)"],
 ["I10","Gentari","Clean energy (PETRONAS)","H","M","Firming partner and possible co-bid; 9.1 GW global RE+storage but only ~257 MW in Malaysia","Partnership framing, not a sales pitch","Corporate; events","30-40 GW ambition; Malaysian footprint far behind global","gentari.com; prior market ledger (M06)"],
 ["I11","TNB","Utility","H","L","Grid, interconnection, and the TNB-Google 24/7 clean energy MoU (30 Nov 2026)","Watch the TNB-Google model closely - it is the template for hourly 24/7 clean supply in Malaysia","Public statements; vendor channels","TNB-Google MoU covers hourly 24/7 clean energy with generation in or adjacent to Google facilities","prior market ledger (M01)"],
 ["I12","AirTrunk / PDG / DayOne and other DC operators","Buyers","H","H","The X1 customer base; Johor concentration; all under firm-power pressure","One named buyer, one study, this quarter","Corporate; DCD events","AirTrunk ~US$3bn committed to Malaysia, 700+ MW Johor; PDG 150MW Johor campus with a US$280m green loan (Nov 2026); DayOne 789 MW IT in Johor","forbes.com; datacenterdynamics.com; princetondg.com"],
 ["I13","CIMB Islamic / Maybank Islamic / Bank Islam","Islamic finance","M","H","Gulf-reach substitute route and green-financing channel for X2","One conversation about what a first-of-kind space energy asset would need to be financeable","Islamic finance forums","CIMB Islamic named Islamic Bank of the Year Asia 2026; Maybank Islamic is the largest Islamic franchise","cimbislamic.com; maybank.com; redmoneyevents.com"],
 ["I14","Skrine / Christopher & Lee Ong (Rajah & Tann Asia)","Law firms","H","M-H","The buyable expertise layer: CRESS, LSS6, data-centre and power transactions, cross-border export","Buy 10-20 capped hours from one firm before hiring any individual advisor","Direct subcontract","Both firms publish named energy partners and detailed CRESS/LSS6 analysis - a free quality signal","skrine.com; christopherleeong.com; rajahtannasia.com"],
 ["I15","IDECS / MYAERO / DSA / MYSA Industry Open Day","Convenings","M","M","Where the named people above actually appear, and where a warm intro is possible","Pick two events per quarter and work them deliberately","Event registration","IDECS speaker pages list MASIC and MEASAT leadership with roles; MYSA ran an Industry Open Day on 24 Nov 2026","idecs.com.my; mysa.gov.my"],
]
w4 = [6,34,22,7,7,50,44,30,54,38]
style_sheet(ws4, h4, w4, rows4,
  note="INSTITUTIONS - the durable layer. Individuals move; these organisations and their published documents do not. I03 (UNITEN's National Energy Centre, which names space-based solar power as a research area) is the most under-exploited asset on this list.")

# ---------------- Sheet 5: Unlisted S1 market ----------------
ws5 = wb.create_sheet("5. Unlisted S1 market")
h5 = ["ID","Pool","Why the names are NOT in this workbook","How to get the names (compliant)","The exact question to ask","Expected yield","Timeline","What you pay"]
rows5 = [
 ["U01","Losing LSS6 bidders' commercial leads","LSS6 RFP documents were bought Jul-Aug 2026; bidders are known to the Energy Commission but the bidder list is not public and losing bidders never publish.","Track tender-result announcements and company statements; identify firms that bid and did not win; approach their BD leads. A losing bidder's commercial lead knows exactly why a Malaysian RE bid fails - and is often immediately available.","'You bid LSS6 and it didn't land. Would you work with us on the firming side, fixed fee per product?'","2-4 names","4-12 weeks","Fixed fee, not retainer"],
 ["U02","Ex-TNB / ex-Energy Commission at GM level","Most never create a public professional footprint; those who do are usually already re-employed by a consultancy.","TNB/ST alumni networks, industry association member lists, and - most reliably - asking everyone you meet who they used to work with.","'Who did you work with at TNB on grid or regulatory that has since left and is now independent?'","3-5 names","2-6 weeks","RM3,000-5,500/day equivalent"],
 ["U03","Ex-PETRONAS / Gentari commercial and offshore operations","GLC alumni are highly networked but low-visibility; many are bound by cooling-off and confidentiality.","PETRONAS vendor registration plus the Activity Outlook ecosystem; offshore service contractor networks.","'Who ran commercial or asset integrity for you offshore that has left and is free to advise?'","3-5 names","4-10 weeks","RM3,000-6,000/day equivalent"],
 ["U04","Boutique Malaysian energy consultancies (2-15 people)","They market the firm, not the individuals; often no team page.","Conference exhibitor lists, tender participant records, and LinkedIn-free discovery via industry directories and event programmes.","'Would you take a fixed-fee product under our prime, with your firm as subcontractor?'","2-3 firms","2-4 weeks","Fixed fee"],
 ["U05","Returning Malaysians from Gulf advisory firms","They are between roles precisely when they are least visible publicly.","Gulf advisory alumni networks; Malaysian diaspora professional groups; referrals from anyone who has worked in Riyadh/Dubai.","'You've just come back from the Gulf - are you free to work with a Malaysian company on Gulf-facing work?'","1-2 names","8-16 weeks","Higher; fixed fee"],
 ["U06","Retired Big-4 / MBB energy practice partners","Retired partners rarely maintain public profiles and often decline inbound.","Referral only, via their former colleagues now inside client organisations.","'Would you review one study a quarter on a fixed fee?'","1-2 names","8-16 weeks","RM5,500-9,000/day equivalent"],
 ["U07","ASEAN-side independents (Singapore, Indonesia)","Deliberately excluded: cross-border personal data collection adds PDPA exposure for little gain at this stage.","Approach through the regional law firm network (I14) or through your DC buyer's own second-country team.","'Who handles firm power for your Indonesian or Singapore sites?'","1-3 names","6-12 weeks","Fixed fee, priced locally"],
 ["U08","Gulf-based advisors (the Haafiz substitute)","Almost entirely relationship-gated; public profiles are marketing, not evidence of deal flow.","Two routes only: (a) Islamic infrastructure finance networks (I13), or (b) a firm-level engagement rather than an individual.","'Name the counterparty who will take the meeting, and what they will buy.'","1-2 names","8-24 weeks","Highest; fixed fee"],
]
w5 = [6,34,50,58,46,12,14,26]
style_sheet(ws5, h5, w5, rows5,
  note="THE HONEST GAP. The best S1 advisor candidates cannot be crawled - they have no public professional footprint, by design. This sheet is the sourcing plan for the market that matters, and it is deliberately built around warm introduction rather than search. U01 is the smartest route on this page and almost nobody uses it.")

# ---------------- Sheet 6: Source log ----------------
ws6 = wb.create_sheet("6. Source log")
h6 = ["ID","Claim / fact used","Source","Date","Read","Confidence","Note"]
rows6 = [
 ["S01","CRESS System Access Charge: initially 25 sen/kWh firm and 45 sen/kWh non-firm, revised to 20 sen/kWh firm and 40 sen/kWh non-firm; reviewed every 3 years, revision capped at 15%; SAC principles to be improved from the 5th regulatory period in 2028","Skrine alert, 'Enhancement of Malaysia's CRESS Framework and Introduction of CRESS Acceleration Package'","2026-09-22","2026-12-06","High","VERIFIES the firmness thesis: firm output pays HALF the access charge of non-firm. It is a grid charge, not a power price - state it that way"],
 ["S02","CRESS Acceleration Package conditions: minimum 10-year Bilateral Energy Supply Contract; commercial operation no later than 31 Dec 2028; no extension of time will be considered","Skrine alert (same)","2026-09-22","2026-12-06","High","The 31 Dec 2028 cliff is the forcing function for every CRESS deal on the table now"],
 ["S03","CRESS guidelines final version published by the Energy Commission, signed by Siti Safinah binti Salleh","st.gov.my CRESS guidelines PDF","2026-11-17","2026-12-06","High","Primary document - read in full before any customer use"],
 ["S04","LSS6: 2,500MW solar + 1,250MW BESS + separate 150MW Bumiputera solar = 2,650MW total; Package 1 2,200MW solar + 1,100MW BESS open tender; Package 2 300MW + 150MW BESS Bumiputera; Package 3 150MW solar only, 10-30MW per bidder; COD by 31 Dec 2029; RM13-15bn investment; bidders must have solar development experience, BESS experience not mandatory; priority to domestically manufactured PV modules; focus on southern Peninsular Malaysia","Rajah & Tann Asia viewpoint on LSS6","2026-07-20","2026-12-06","High","RESOLVES the earlier 2,500 vs 2,650 discrepancy: 2,500 open + 150 Bumiputera = 2,650"],
 ["S05","Gentari leadership: Sushil Purohit Group CEO & MD; Bernard Esselinckx Chief Renewables Officer from 1 Aug 2026; Nick Wright Chief Commercial Officer; M. Huzaini Ghazali Chief Hydrogen Officer from 1 Oct 2026","gentari.com leadership page and appointment notices","2026","2026-12-06","High","Official source"],
 ["S06","Energy Commission: Datuk Seri Asri bin Hamidon Chairman from 1 Jan 2026; Puan Siti Safinah binti Salleh CEO from 1 Feb 2025","st.gov.my commission and management pages","2026","2026-12-06","High","Official source"],
 ["S07","MYSA Director-General Datuk Azlikamil Napiah; National Space Policy 2030 targets 1% of national economy from space by 2030","The Star / Bernama / mysa.gov.my","2026-09-29","2026-12-06","High","Consistent across multiple sources"],
 ["S08","MIGHT President & CEO Ts. Rushdi Abdul Rahim; MIGHT work on downstream space sector and a low-altitude economy mini sandbox","might.org.my CEO's feature; Bernamabiz","2026","2026-12-06","High","Official plus news"],
 ["S09","UNITEN National Energy Centre research areas include hydrogen, SPACE-BASED SOLAR POWER, magma power and algae; IEPRe est. 2009; ISE est. 2012 and a HICoE; NEC spearheaded by TNB","tnb.com.my ESG story; uniten.edu.my research pages","2026","2026-12-06","High","★ Highest-value single finding in this crawl: a named TNB-owned institution already researching SBSP"],
 ["S10","Uzma has in-house satellite manufacturing; UZMA SAT-1 launched Jan 2025; 9M FY2026 revenue RM914.4m up 79%; Uzma Space & Defence MoU with Boustead and ASELSAN at DSA 2026; Dato' Kamarul Redzuan Muhamed is Group CEO and MASIC President","uzmagroup.com; Bernama; The Edge; masic.my","2025-2026","2026-12-06","High","Partner candidate for P4"],
 ["S11","MEASAT leadership: Yau Chyong Lim COO, Ganendra Selvaraj CCO, John Loke Kar Pun CTO (appointed Apr 2026), Simon Cathcart Director and Acting CEO of MEASAT Satellite Services; MEASAT wants sovereign SpaceTech prioritised in Budget 2027 and targets >RM10bn space revenue by 2030","measat.com leadership; NST; SatelliteToday","2026-09-23","2026-12-06","High","Leadership from official page"],
 ["S12","Data centre scale: AirTrunk ~US$3bn committed to Malaysia and 700+ MW in Johor, Head of Malaysia Pei Jet (PJ) Lim; PDG 150MW Johor campus, US$280m green loan Nov 2026, chairman/CEO Rangu Salgame, COO Varoon Raghavan; DayOne 789 MW IT in Johor","Forbes; DataCenterDynamics; princetondg.com; AirTrunk press release","2024-2026","2026-12-06","High","Capacity figures vary by source and definition - quote with the source attached"],
 ["S13","Islamic finance leadership: Ahmad Shahriman Mohd Shariff CEO Group Islamic Banking CIMB Islamic (name spelling varies across sources); Mohamad Yasin bin Abdullah GCEO Islamic Banking and CEO Maybank Islamic; Raja Teh Maimunah Raja Abdul Aziz Group CEO Bank Islam","cimbislamic.com; maybank.com; redmoneyevents.com IFN Asia 2026","2026","2026-12-06","Medium","Spelling of the CIMB name differs between sources - verify before addressing a letter"],
 ["S14","Law firm energy partners: Skrine (Richard Khoo, Rachel Chiah); Christopher & Lee Ong / Rajah & Tann Asia (Lim Siaw Wan, Chris Tan, Jack Chor, Shemane Chan, Jennifer Lee)","skrine.com; christopherleeong.com; rajahtannasia.com","2026","2026-12-06","High","All from the firms' own published pages and named article contacts"],
 ["S15","SEDA CEO Dato' Hamzah bin Hussin; Chief Strategy Officer Saiful Hakim bin Abdul Rahman; MGTC group CEO vacancy - Ir. Ts. Shamsul Bahar Mohd Nor resigned Jan 2025 and Saiful Adib bin Abdul Munaff was appointed acting group CEO","seda.gov.my management team; mgtc.gov.my press releases","2025-2026","2026-12-06","Medium","MGTC leadership status unclear for 2026 - re-check before use"],
 ["S16","MASIC leadership: Dato' Kamarul Redzuan Muhamed President; Dato' Dr. Sean Seah Vice-President and Chairman of SpaceTech Malaysia Association; Dr. Norilmi Amilia Ismail Assistant Secretary","masic.my/about/our-team; idecs.com.my speaker pages","2026","2026-12-06","Medium","Titles from conference listings - verify before contact"],
 ["S17","METHOD NOTE: no LinkedIn profiles were accessed; no data broker, contact-harvesting or people-search service was used; every named individual appears because their own organisation, an official document or a published byline names them","This workbook","2026-12-06","2026-12-06","High","ZoomInfo and LinkedIn results appeared in search output and were deliberately NOT used as sources"],
]
w6 = [6,66,46,12,12,11,52]
style_sheet(ws6, h6, w6, rows6,
  note="SOURCE LOG - every claim that produced a name or a number, with its provenance. S01 is the one to re-read before any customer document: it settles the firmness argument, and corrects the framing from 'power price' to 'system access charge'.")

for s in wb.worksheets:
    s.sheet_view.showGridLines = False
ws2.sheet_properties.tabColor = GREEN
ws3.sheet_properties.tabColor = "9DC3E6"
ws5.sheet_properties.tabColor = AMBER

wb.save("/workspace/aphelia-sbsp-pipeline/aphelia-advisor-candidates-v1.xlsx")
print("saved")
