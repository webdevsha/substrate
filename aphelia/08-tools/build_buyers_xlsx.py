import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

NAVY="1F3864"; BLUE="2E5C8A"; GREY="F2F2F2"; AMBER="FFF2CC"; GREEN="E2EFDA"; RED="FCE4E4"; TEAL="D9E2F3"
HDR_FONT=Font(bold=True,color="FFFFFF",size=10); HDR_FILL=PatternFill("solid",fgColor=BLUE)
TITLE_FONT=Font(bold=True,size=14,color=NAVY); SUB_FONT=Font(italic=True,size=9,color="595959")
BODY=Font(size=9); WRAP=Alignment(wrap_text=True,vertical="top")
THIN=Border(*[Side(style="thin",color="BFBFBF")]*4)

wb=openpyxl.Workbook()

def style_sheet(ws,headers,widths,rows,note,freeze="A3",height=None):
    ws["A1"]=note; ws["A1"].font=SUB_FONT; ws["A1"].alignment=Alignment(wrap_text=True,vertical="top")
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=len(headers)); ws.row_dimensions[1].height=height or 36
    for i,h in enumerate(headers,1):
        c=ws.cell(row=2,column=i,value=h); c.font=HDR_FONT; c.fill=HDR_FILL
        c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center")
    ws.row_dimensions[2].height=32
    for r,row in enumerate(rows,3):
        for i,v in enumerate(row,1):
            c=ws.cell(row=r,column=i,value=v); c.font=BODY; c.alignment=WRAP; c.border=THIN
        if r%2==0:
            for i in range(1,len(headers)+1): ws.cell(row=r,column=i).fill=PatternFill("solid",fgColor=GREY)
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes=freeze; ws.auto_filter.ref=f"A2:{get_column_letter(len(headers))}{len(rows)+2}"

# ================= SHEET 1 =================
ws=wb.active; ws.title="1. The finding"
ws.column_dimensions["A"].width=3; ws.column_dimensions["B"].width=30; ws.column_dimensions["C"].width=112
ws["B1"]="Who pays for studies, and who they pay"; ws["B1"].font=TITLE_FONT
ws["B2"]="Compiled 6 Dec 2026 from public tender notices, award announcements, published report credits and company releases. No gated sources, no brokers. Every claim in sheet 7 has a link."
ws["B2"].font=SUB_FONT; ws["B2"].alignment=Alignment(wrap_text=True,vertical="top")
ws.merge_cells("B2:C2"); ws.row_dimensions[2].height=30

def block(r,label,text,fill=None):
    a=ws.cell(row=r,column=2,value=label); a.font=Font(bold=True,size=9,color=NAVY); a.alignment=Alignment(wrap_text=True,vertical="top")
    b=ws.cell(row=r,column=3,value=text); b.font=BODY; b.alignment=Alignment(wrap_text=True,vertical="top")
    if fill:
        for c in (a,b): c.fill=PatternFill("solid",fgColor=fill)
    ws.row_dimensions[r].height=max(16,12*(len(text)//104+1)+4)

rows=[
 ("THE HEADLINE","Only six kinds of buyer in Malaysia commission energy studies on a repeating basis, and they all publish the awards. Everything else is one-off and not worth a sales cycle.",GREEN),
 ("1. THE REGULATOR BUYS EVERY CYCLE","The Energy Commission (Suruhanjaya Tenaga) is the most reliable repeat buyer in the country. It tenders named consultancy studies with a published tender number, an MOF field-code requirement and a stated minimum equity. Two live examples from 2026: 'Appointment of Consultant for Development of a Competitive Gas Market Structure for Peninsular Malaysia Study' (ST/PRL/T-03/2026, issued 6 May 2026, closed 28 May 2026) and a much larger 'Consultancy Services for Incentive-Based Regulation Framework Enhancement, Benchmarking, Cost Allocation, Performance and Regulatory Audit, and Electricity Tariff Review' (Sep 2026), which references a study value above RM1 million. It re-tenders every regulatory period. It is a market, not a relationship.",None),
 ("2. THE GLCs BUY JOINTLY","TNB and PETRONAS jointly appointed Black & Veatch for the national green-hydrogen commercialisation study (announced 5-6 Jun 2024). That is the single most important precedent in this workbook: two GLCs, one study, one foreign prime, no local prime. They also buy separately - PETRONAS appointed Xodus for CCS conceptual engineering (2021) and RINA for CCS FEED (2025); it keeps Petrofac-RNZ on a five-year multi-discipline consulting contract.",None),
 ("3. THE MINISTRIES BUY NARROW SPECIALISTS","The Ministry of Economy (then EPU) commissioned ISIS Malaysia to prepare the national energy policy study to 2020, and appointed MPRC for a 12MP development study in 2021. Most usefully, the Ministry of Finance flew in Alton Aviation Consultancy - a small specialist boutique, not a Big Four - to assess AirAsia's funding needs (Sep 2026). Ministries will hire a narrow expert when the question is narrow. That is the opening for a small firm.",AMBER),
 ("4. DEVELOPMENT PROGRAMMES BUY STUDIES AS DELIVERABLES","ASEAN Centre for Energy commissions studies and names the consulting team in the published report: DNV and Delphos for the AIMS III interconnection work, Ricardo PLC for another phase, and a consortium of CIERA Group, PT Hatfield Indonesia, DDA International and Novirianti & Associates for the regional SESA study. ADB buys transaction advice (Synergy Consulting as financial, economic and commercial expert on utility-scale solar) and opened a resident Malaysia office in Sep 2026. UK PACT 2.0 launched 11 Dec 2025 with GBP1.4m for Malaysia and delivers its work through commissioned consultants.",None),
 ("5. THE OPERATORS BUY PRIVATELY","Data-centre and infrastructure owners buy constantly but publish little. The visible ones: HSS Integrated appointed PMC for a 10.06 MW data centre EPCC in Bagan Datuk with a USD5.38m services scope; JLG and Mitsui signed an MoU in Dec 2026 to run a joint feasibility study for a hyperscale data centre plus solar farm in Johor. Private, fast, no MOF code needed, but also no published list to mine.",None),
 ("6. EVERYONE NEEDS A MALAYSIAN PARTNER","This is the structural fact that matters most. When a foreign firm wins a Malaysian energy study, a local firm is named alongside it as partner. Poyry (now AFRY) won owner's engineer for the Track 4A 1.4GW CCGT and 'was assisted in the assignment by its local partner, Minconsult Sdn Bhd'. The same Minconsult pattern repeats across power projects. Foreign primes have the methodology and the brand; they do not have a Kuala Lumpur bench.",GREEN),
 ("SO THE FASTEST ROUTE IS NOT SELLING TO BUYERS","Two ways to get paid, and the second is faster: (A) bid direct to the six repeat buyers - blocked until MOF registration and a track record exist; (B) be the Malaysian specialist partner inside somebody else's winning bid - available now, no MOF code required, and it builds the track record that unlocks route A later. Do B while clearing the gates for A.",AMBER),
 ("WHAT APHELIA SELLS INTO THESE BIDS","Not 'space solar'. Three things a foreign prime or a local engineering firm genuinely cannot supply: (1) firm-capacity valuation - what 24/7 firmness is worth against firm grid supply, BESS and non-firm CRESS; (2) CRESS and Malaysian regulatory structuring depth as at the 17 Nov 2026 guidelines and the 31 Dec 2028 COD deadline; (3) wireless and remote power engineering for offshore, island and hard-to-wire sites. Those are the subcontracted work packages.",None),
 ("THE HONEST CONSTRAINT","Almost every firm in sheet 3 is bigger than Aphelia and most are foreign. They will subcontract a work package, not hand over a prime role. Price the work package, do it well, get named in the report, and use the citation to bid directly next cycle. Expect the first paid subcontracted work in one to two quarters, not one to two months.",RED),
 ("HOW TO READ THIS WORKBOOK","Sheet 2 the repeat buyers with evidence. Sheet 3 the consultants who actually win, and what each one lacks. Sheet 4 who is entrenched with whom. Sheet 5 the four channel plays with the exact ask. Sheet 6 the registration gates - boring, decisive. Sheet 7 evidence.",None),
 ("RULES","No contact harvesting, no broker data, no gated sources. Named individuals appear only where a tender, report credit or company release names them. Do not bid for government work with success fees - MACC Act s.17A exposure. Nothing here is legal or procurement advice; confirm MOF and ST requirements with them directly before committing money.",None),
]
r=4
for a,b,f in rows:
    block(r,a,b,f); r+=1

# ================= SHEET 2: repeat buyers =================
ws2=wb.create_sheet("2. Repeat buyers")
H2=["ID","Buyer","Type","Evidence they outsource (what was bought, who won, when)","Repeat pattern","Typical cheque","Payment style","How you get in (the gate)","Reachable by Aphelia now?","Product fit","Confidence"]
W2=[6,25,14,62,40,16,15,42,20,10,11]
rows2=[
 ["RB01","Suruhanjaya Tenaga (Energy Commission)","Regulator","Gas Market Structure Study for Peninsular Malaysia - consultant tender ST/PRL/T-03/2026, issued 6 May 2026, closed 28 May 2026. IBR Framework Enhancement / benchmarking / cost allocation / regulatory audit / tariff review consultancy, Sep 2026, study value above RM1m. Historic: PwC Advisory as financial adviser, Sinclair Knight Merz as technical adviser, Christopher Lee & Co as legal adviser for the CCGT competitive bidding exercise","Tenders named consultancy studies every regulatory cycle; re-tenders when the regulatory period turns","RM200k - RM1m+","Fixed-price tender","Register on ST procurement portal; MOF consultancy field code 340103 (Economic Studies) or 341001 (Energy Management Studies); minimum total equity RM200,000","Not yet - blocked on MOF registration","X2, X4","High"],
 ["RB02","TNB and PETRONAS jointly","GLC pair","Green hydrogen commercialisation feasibility study awarded to Black & Veatch, announced 5-6 Jun 2024, to validate the TNB-PETRONAS Joint Feasibility Study Agreement of 1 Aug 2023","Joint studies on national energy vectors; recurring where policy requires a national answer","RM1m - RM5m+","Fixed-price, prime contract","Vendor registration with each; typically an invited or pre-qualified process","No - scale and prequalification","X2 (as sub)","High"],
 ["RB03","PETRONAS","GLC","Xodus - conceptual engineering design for the Kasawari CCS project (2021). RINA - FEED for its flagship CCS project (Oct 2025). Black & Veatch - hydrogen (with TNB). Petrofac-RNZ - five-year multi-discipline consulting services (2014). Independent Consulting Ltd - aeronautical study for RAPID. Also appoints named individuals as advisors, e.g. Dato' Seri TPr Dr Maimunah Mohd Sharif as Property Advisor from 17 Nov 2025","Continuous - technical studies, FEED, specialist advisory, and personal advisory appointments","RM500k - RM10m+","Fixed-price or frame agreement","PETRONAS vendor registration; long prequalification; Activity Outlook 2026-2028 is the procurement map","No - long lead, but the advisory-seat precedent is real","X4, X6, X7","High"],
 ["RB04","Ministry of Economy (EPU)","Ministry","ISIS Malaysia commissioned by EPU to prepare the national energy policy study to 2020. MPRC appointed by the Ministry in 2021 to conduct a study as part of 12MP development studies","Each national plan and policy cycle","RM300k - RM3m","Fixed-price, ePerolehan tender","ePerolehan registration; MOF consultancy codes; typically a pre-qualified panel for policy studies","No - panel and track record required","X3, X2","High"],
 ["RB05","ASEAN Centre for Energy (ACE)","Regional body","AIMS III Phase 3 minimum technical standards - earlier draft prepared by the consulting team from DNV and Delphos; a parallel AIMS III phase prepared by Ricardo PLC; regional SESA study facilitated by CIERA Group with PT Hatfield Indonesia, DDA International and Novirianti & Associates","Publishes studies continuously; names the consulting team in the document itself","RM100k - RM800k","Fixed-price, often donor-funded","ACE procurement and donor programme calls. Note: ACE names lead authors in-house and credits external teams - so a contribution is citable","Yes - the most accessible of the six","X2, X4","High"],
 ["RB06","Asian Development Bank","MDB","Synergy Consulting appointed as financial, economic and commercial expert for utility-scale solar under an ADB transaction advisory mandate. Multiple regional energy TAs (TA-10480, TA-10841, RCEP-related energy connectivity). Opened a resident Malaysia office Sep 2026","Continuous pipeline of energy TAs across ASEAN; Malaysia is now a resident-office market","USD100k - USD1m","Fixed-price TA contract","ADB Consultant Management System registration; firm and individual consultant routes","Yes - register now, individual-consultant route is open","X2, X4","High"],
 ["RB07","UK PACT 2.0 (FCDO)","Donor programme","Launched 11 Dec 2025 in Kuala Lumpur with GBP1.4m for Malaysia; phase 1 (2020-2023) funded 5 projects; delivery is through commissioned consultants and grantees (e.g. Forever Sabah on off-grid community renewables in Sabah)","Grant rounds, roughly annual","GBP50k - GBP500k","Grant, competitive call","Respond to published grant calls; partner with a Malaysian delivery organisation","Yes - open calls","X6, X3","High"],
 ["RB08","Ministry of Finance","Ministry","Appointed Alton Aviation Consultancy - a specialist aviation boutique - to assess AirAsia's funding requirements, Sep 2026","Ad hoc but precedent-setting: narrow question, narrow specialist, direct appointment","Unknown - likely RM200k - RM1m","Direct appointment or limited tender","Relationship and demonstrated narrow expertise; no open portal for direct appointments","Possible but relationship-led","X4","High"],
 ["RB09","SEDA Malaysia / PETRA","Agency","Commissioned the technical assistance appointment underpinning the National Renewable Energy Policy and Action Plan (NREPAP) update - SEDA is entrusted by PETRA to develop and update it","Each policy revision cycle","RM200k - RM1m","Fixed-price tender","SEDA/PETRA procurement; MOF codes","Not yet","X3, X1","Medium"],
 ["RB10","MIDA","Agency","Publishes sector analysis and runs the DCTF secretariat; commissions and co-produces sector studies with consultants (PwC's Global Data Centre Outlook 2026-50 is the kind of document that circulates in this ecosystem)","Continuous, but often as co-production or thought-leadership rather than paid tender","RM50k - RM300k","Co-production or small tender","MIDA events, published releases, direct engagement on a defined deliverable","Yes - the co-production route","X1, X3","Medium"],
 ["RB11","Data-centre and infrastructure owners","Private","HSS Integrated appointed PMC for the EPCC of a 10.06 MW data centre in Bagan Datuk, Perak, with a USD5.38m services scope. JLG and Mitsui signed an MoU in Dec 2026 to run a joint feasibility study for a hyperscale data centre plus solar farm in Johor (STeP)","Continuous and private; every campus gets a feasibility, an owner's engineer and a power study","RM100k - USD5m+","Fixed-price","Direct commercial relationship; no public portal","Yes - fastest of all, see the P2 buyer map","X1, X6","High"],
 ["RB12","State governments and state agencies","State","State structure and development plans are prepared by consultants; Invest Selangor and Invest Johor commission sector and positioning work","Each state plan cycle and each investment push","RM100k - RM1m","Fixed-price tender","State procurement; MOF codes; often a closed shortlist","Partly","X3","Low - weaker public evidence"],
]
style_sheet(ws2,H2,W2,rows2,"REPEAT BUYERS, ranked by strength of evidence that they pay outsiders repeatedly. RB01 is the cleanest market: named studies, published tender numbers, stated equity thresholds. RB05, RB06 and RB07 are the three Aphelia can realistically reach this quarter without MOF registration.",height=42)

# ================= SHEET 3: consultants who win =================
ws3=wb.create_sheet("3. Consultants who win")
H3=["ID","Firm","Origin / type","Malaysia work won (evidence)","Strong at","What they lack that Aphelia has","Team-with angle (the ask)","Who to approach","Route","Confidence"]
W3=[6,24,17,56,32,40,44,26,26,11]
rows3=[
 ["C01","Black & Veatch","US, global engineering","Appointed by TNB and PETRONAS to run the national green hydrogen commercialisation study (Jun 2024), validating their joint feasibility study","Bankable techno-economic studies, hydrogen, gas, large-scale infrastructure; GLC trust","Malaysian firm-capacity and CRESS specificity; anything wireless or space-based; local grid politics","Supply the Malaysian regulatory and firmness layer on the next GLC study; be the named local partner","Regional power/energy business lead (APAC)","Corporate BD; GLC co-bid; industry events","High"],
 ["C02","Xodus","UK, energy consultancy","Awarded PETRONAS' first complete CCS conceptual engineering design, Kasawari (2021); work secured under a broader engineering services contract","CCS, subsurface, upstream decarbonisation","Firm clean power, firmness valuation, Malaysian RE market design","Pair on firm-power or hybrid decarbonisation scopes for PETRONAS","Asia energy transition lead","Corporate BD","High"],
 ["C03","RINA","Italy, engineering and certification","Awarded FEED for PETRONAS' flagship CCS project (Oct 2025)","FEED, certification, assurance","Malaysian energy market design; SBSP; wireless power","Assurance and certification partner on any pilot Aphelia designs","Malaysia/Asia energy lead","Corporate BD","High"],
 ["C04","DNV","Norway, assurance and advisory","Prepared the earlier draft of the ACE AIMS III Phase 3 minimum technical standards for interconnections, with Delphos","Technical standards, interconnection, assurance, energy transition forecasting","Malaysian CRESS depth; SBSP; local delivery bench","Technical co-author on ASEAN interconnection and firmness; DNV brings standards authority, Aphelia brings Malaysian specifics","Asia Pacific energy systems lead","ACE-adjacent; corporate BD","High"],
 ["C05","Ricardo PLC","UK, environmental and energy consultancy","Prepared an earlier phase of the ACE AIMS III study (credited in the published report)","Policy and technical studies, environmental assessment","Firm power valuation; SBSP; Malaysian commercial structuring","Policy-study partner for ASEAN-level work","Asia energy and climate lead","ACE-adjacent; corporate BD","High"],
 ["C06","Delphos International","US, development finance advisory","Co-prepared the AIMS III Phase 3 draft with DNV","DFI and blended-finance structuring","Technical depth; Malaysian grid and regulatory practice","Finance structuring partner when a client needs a fundable story","Managing director, Asia","Corporate BD","Medium"],
 ["C07","CIERA Group (+ PT Hatfield Indonesia, DDA International, Novirianti & Associates)","Consulting consortium","Delivered the regional Strategic Environmental and Social Assessment (SESA) study for ACE; facilitated its second consultation forum","Consortium assembly, environmental and social assessment","Energy economics; SBSP; Malaysian power markets","Join the next consortium in an energy-economics seat","Consortium lead","ACE-adjacent","Medium"],
 ["C08","Synergy Consulting","India/US, transaction advisory","Appointed by ADB as the financial, economic and commercial expert for utility-scale solar development under an ADB transaction advisory mandate","Transaction advisory, PPP structuring, DFI-facing financial models","Technology depth in frontier firm power; SBSP","Technical expert seat on an ADB or DFI transaction - they run the numbers, Aphelia supplies the technology case","Partner, Asia power","ADB-adjacent; corporate BD","High"],
 ["C09","PwC Malaysia / PwC Advisory","Big Four","Financial adviser to the Energy Commission for the CCGT competitive bidding exercise. Publishes the Global Data Centre Outlook 2026-50 covering Malaysia's data-centre investment case","Access, policy relationships, financial modelling, brand trust with regulators and GLCs","Engineering and technology depth; SBSP; wireless power; no delivery bench for deep technical work","Be the technical sub-consultant on their energy and DC engagements - they win the relationship, Aphelia supplies the engineering credibility","Energy, utilities and resources leader; Martijn Peeters is CEO of PwC South East Asia Consulting from Jul 2026","Corporate BD; teaming on specific bids","High"],
 ["C10","Jacobs (formerly Sinclair Knight Merz)","US, technical consultancy","Sinclair Knight Merz served as technical adviser to the Energy Commission for the CCGT competitive bidding exercise; Jacobs later won a solar PV plant contract under the LSS3 programme (2020)","Technical advisory to regulators, large power engineering","Malaysian firmness market design; SBSP; nimble local delivery","Technical partner on regulator-facing studies","Asia power and energy lead","Corporate BD","High"],
 ["C11","Alton Aviation Consultancy","Hong Kong/US, specialist boutique","Appointed by the Ministry of Finance to assess AirAsia's funding requirements (Sep 2026)","Being a narrow, credible specialist that a ministry can hire fast","Aviation only - not a competitor at all","This is the positioning template, not a partner: proof that a small specialist beats a Big Four on a narrow question","-","-","High"],
 ["C12","Minconsult Sdn Bhd","Malaysia, engineering consultancy since 1962","Local partner to Poyry/AFRY on owner's engineer services for the Track 4A 1.4GW CCGT; carries power, renewables and small-hydro feasibility work","Malaysian engineering delivery, power plant design, the local-partner role itself; deep TNB-adjacent relationships","Frontier technology; space; firmness economics as a product; commercial and policy framing","THE most important partner in this sheet: offer the SBSP and firmness work package inside their power studies, and learn the local-partner mechanics from them","Senior power division lead","Direct; engineering industry bodies (IEM/BEM)","High"],
 ["C13","HSS Integrated / HSS Engineers Berhad","Malaysia, listed engineering consultancy","Appointed PMC for the EPCC of a 10.06 MW data centre in Bagan Datuk, Perak, USD5.38m services scope; ECRL supervising consultant; KL-SG HSR design package","Project management consultancy, data-centre delivery, rail and infrastructure","Power technology economics; SBSP; energy market design","Data-centre power specialism they currently buy in or do without - a clean subcontract seat","Group CEO office; Ir. Sh Azlina has spoken publicly for HSS","Direct; BEM/IEM","High"],
 ["C14","Ranhill","Malaysia, engineering and power","Long-standing Malaysian power and infrastructure consultancy and power asset owner/operator; pursues detailed site studies before developing","Local power development, engineering, O&M","Frontier generation technology; space; firmness productisation","Co-develop a pilot site: they have land and grid access, Aphelia has the power technology","Group strategy / business development","Direct","Medium"],
 ["C15","AREA Group (AREA Market Intelligence)","Malaysia, research house","Publishes the Malaysia Data Centre Report quarterly; Q1-Q2 2026 edition 'The Capacity Reckoning' stress-tests headline industry numbers","Data-centre market data and independent market numbers","Power engineering and firmness economics; SBSP","Co-branded research: they own the DC data, Aphelia owns the power answer. A joint paper reaches every operator in the country","Research director","Direct","Medium"],
 ["C16","IDCS (I Data Centre Solutions)","Malaysia, DC consultancy","Markets data-centre feasibility studies covering economic, technical, legal and scheduling factors","DC design and feasibility for operators","Energy supply economics, firmness, CRESS, SBSP","Bolt-on energy module to their DC feasibility product, sold as part of their study","Managing director","Direct","Medium"],
 ["C17","ISIS Malaysia","Malaysia, policy research institute","Commissioned by EPU to prepare the national energy policy study to 2020","Policy research, convening, government trust","Engineering and technology validation; commercial modelling","Co-author: they hold the policy relationship, Aphelia supplies the technical case for firm clean capacity","Energy policy programme lead","Direct; policy events","High"],
 ["C18","MPRC","Malaysia, public policy research consultancy","Appointed by the Ministry of Economy (then EPU) in 2021 to conduct a study as part of the 12th Malaysia Plan development studies","Government study delivery, plan-cycle relationships","Energy technology depth; SBSP; engineering","Same co-author model as ISIS","Research leadership","Direct","Medium"],
]
style_sheet(ws3,H3,W3,rows3,"THE CONSULTANTS WHO ACTUALLY WIN. Read column F, not column E: the value is in what each firm cannot do. C12 Minconsult and C13 HSS are the two most useful Malaysian partners; C09 PwC and C01 Black & Veatch are the two most useful foreign primes. C11 is not a partner at all - it is proof of the positioning that works on a ministry.",height=42)

# ================= SHEET 4: matrix =================
ws4=wb.create_sheet("4. Entrenchment map")
ws4["A1"]="WHO IS ENTRENCHED WITH WHOM. A filled cell means public evidence of that firm winning work from that buyer. Read across a buyer to see who you are up against; read down a firm to see which door it opens. Blank means no public evidence - not proof of absence."
ws4["A1"].font=SUB_FONT; ws4["A1"].alignment=Alignment(wrap_text=True,vertical="top")
buyers=["Energy Commission","TNB","PETRONAS","Min. of Economy / EPU","ACE","ADB","UK PACT","Min. of Finance","DC operators"]
firms=[
 ("Black & Veatch",{"TNB":"yes","PETRONAS":"yes"}),
 ("Xodus",{"PETRONAS":"yes"}),
 ("RINA",{"PETRONAS":"yes"}),
 ("Petrofac-RNZ",{"PETRONAS":"yes"}),
 ("DNV",{"ACE":"yes"}),
 ("Delphos",{"ACE":"yes"}),
 ("Ricardo PLC",{"ACE":"yes"}),
 ("CIERA consortium",{"ACE":"yes"}),
 ("Synergy Consulting",{"ADB":"yes"}),
 ("PwC",{"Energy Commission":"yes"}),
 ("Jacobs / SKM",{"Energy Commission":"yes"}),
 ("Alton Aviation",{"Min. of Finance":"yes"}),
 ("ISIS Malaysia",{"Min. of Economy / EPU":"yes"}),
 ("MPRC",{"Min. of Economy / EPU":"yes"}),
 ("Minconsult",{"TNB":"yes"}),
 ("HSS Integrated",{"DC operators":"yes"}),
 ("Ranhill",{}),
 ("AREA Group",{}),
 ("IDCS",{"DC operators":"yes"}),
]
ws4.cell(row=3,column=1,value="Firm / consultant").font=HDR_FONT
ws4.cell(row=3,column=1).fill=HDR_FILL
for j,b in enumerate(buyers,2):
    c=ws4.cell(row=3,column=j,value=b); c.font=HDR_FONT; c.fill=HDR_FILL
    c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center")
ws4.row_dimensions[3].height=40
for i,(f,d) in enumerate(firms,4):
    c=ws4.cell(row=i,column=1,value=f); c.font=Font(size=9,bold=True); c.alignment=Alignment(vertical="center")
    c.border=THIN
    for j,b in enumerate(buyers,2):
        cell=ws4.cell(row=i,column=j,value="●" if b in d else "")
        cell.alignment=Alignment(horizontal="center",vertical="center"); cell.border=THIN
        cell.fill=PatternFill("solid",fgColor=GREEN if b in d else "FFFFFF")
        cell.font=Font(size=11,color="375623")
ws4.column_dimensions["A"].width=26
for j in range(2,2+len(buyers)): ws4.column_dimensions[get_column_letter(j)].width=14
r=4+len(firms)+1
notes=[
 "WHAT THE MAP SAYS: no single firm is entrenched everywhere. The Energy Commission buys financial advisers and technical advisers separately - that is two seats, not one. ACE splits work across three or four different consulting teams per study, which means it is the easiest buyer to enter.",
 "THE GAP: nobody in the grid is an SBSP or firm-capacity specialist. Every filled cell is a generalist engineering, assurance or policy firm. The specialist seat does not exist yet - that is the opening, and it is why 'partner with a generalist' works better than competing with one.",
 "DC OPERATORS column is thin only because they don't publish. Assume every campus has an owner's engineer and a feasibility consultant you cannot see. See the P2 buyer map for the named operators.",
]
for n in notes:
    c=ws4.cell(row=r,column=1,value=n); c.font=BODY; c.alignment=Alignment(wrap_text=True,vertical="top")
    ws4.merge_cells(start_row=r,start_column=1,end_row=r,end_column=1+len(buyers))
    ws4.row_dimensions[r].height=40; r+=1

# ================= SHEET 5: channel plays =================
ws5=wb.create_sheet("5. Channel plays")
H5=["#","Play","What it is","Why it works (the evidence)","The exact ask","Send to","What Aphelia must have ready","Time to first revenue","Risk"]
W5=[4,28,46,50,52,30,40,16,40]
rows5=[
 [1,"Local partner inside a foreign prime's bid","Get named as the Malaysian specialist on a study a foreign firm is already bidding for","Poyry/AFRY won owner's engineer on the Track 4A 1.4GW CCGT and was 'assisted by its local partner, Minconsult Sdn Bhd'. Foreign primes must show local presence; it is cheaper for them to subcontract than to hire","'On your Malaysian firm-power and CRESS work packages, we can supply the Malaysian regulatory and firmness analysis, named in the report. Two pages of our method attached - can we be on your next bid team?'","Black & Veatch APAC power; DNV Asia Pacific energy systems; Ricardo Asia energy; Jacobs Asia power","A two-page method note and one worked example (even a self-funded one). A rate card. Clarity that Aphelia is not competing for the prime","1-2 quarters","You get the work package, not the credit. Negotiate named authorship in the report - that citation is the whole point"],
 [2,"Specialist seat in a consortium","Join a multi-firm consortium in the energy-economics seat rather than leading it","ACE's SESA study was delivered by a consortium of CIERA Group, PT Hatfield Indonesia, DDA International and Novirianti & Associates. ACE names the team in the report","'Your consortium covers environmental and social assessment. We can cover firm-capacity economics and Malaysian power market design. Can we join the next energy study as the economics partner?'","CIERA Group; and directly to ACE's study leads","A one-page capability statement framed as a consortium role, not a firm brochure","1-2 quarters","Consortium leads capture the relationship; you are a supplier to them"],
 [3,"Technical sub-consultant to a Big Four or policy institute","Supply the engineering and technology layer under a firm that owns the client relationship","PwC was financial adviser to the Energy Commission for the CCGT bidding exercise; ISIS Malaysia was commissioned by EPU for the national energy policy study. Both sell advice that leans on technical validation they do not staff in-house","'You hold the client and the financial model. We supply the firm-power technology case and the SBSP diligence. Fixed fee per engagement, no client contact unless you want it.'","PwC Malaysia energy, utilities and resources leader; ISIS Malaysia energy programme; MPRC","A tight technical scope you can price per engagement, and a signed NDA template","1 quarter","White-labelled work builds no brand - insist on a footnote or a named author"],
 [4,"Bolt-on module to a Malaysian engineering firm's existing product","Sell an energy module that sits inside a product they already sell","HSS Integrated sells PMC for data-centre EPCC (USD5.38m scope on one 10.06 MW project); IDCS sells DC feasibility studies. Neither markets firm-power economics","'Your DC feasibility covers design, cost and schedule. We add the energy module - firm vs non-firm supply, CRESS structuring, on-site generation comparison - under your brand, your margin on top.'","HSS Integrated group CEO office; IDCS managing director; Minconsult power division","A standard module specification with a fixed price and a 3-week turnaround","1 quarter","They may simply hire one energy engineer instead. Move fast and price to make that uneconomic"],
 [5,"Register on the buyer panels yourself","Clear MOF registration and buyer vendor lists so Aphelia can bid direct","The Energy Commission specifies MOF consultancy field codes 340103 or 341001 and minimum total equity of RM200,000 in its own tender notices. ADB runs a Consultant Management System; PETRONAS and TNB run vendor registration","Register: MOF consultancy codes, ST vendor, ADB CMS, PETRONAS and TNB vendor lists","Own back office, company secretary, and the Energy Commission (for the 341001 endorsement)","Company documents, three permanent staff, minimum equity, endorsed field codes","1-2 quarters to register; 2-4 quarters to first award","The IBR study references a value above RM1m - track record is the real barrier, not registration"],
 [6,"Grant-delivered study","Get paid by a donor programme to produce the study a buyer needs but cannot fund","UK PACT 2.0 launched 11 Dec 2025 with GBP1.4m for Malaysia and delivers through commissioned consultants and grantees; phase 1 funded five projects including Forever Sabah's off-grid community renewables work in Sabah","'We propose a firm-power and remote-electrification study for [state/offtaker], co-delivered with [local partner].'","UK PACT Malaysia programme team; FCDO KL","A Malaysian delivery partner and a state-level beneficiary who will write a letter of support","2-3 quarters (grant cycles)","Grant cycles are slow and reporting-heavy"],
 [7,"Co-branded research with a data house","Publish a joint paper with someone who already owns the audience","AREA Group publishes the Malaysia Data Centre Report quarterly; PwC publishes a Global Data Centre Outlook. Both reach the exact buyers who need firmness answers","'You own the capacity data. We can co-author the power and firmness chapter - our name, your distribution.'","AREA Market Intelligence research director; PwC DC team","A genuinely new number or framework, not a marketing chapter","1 quarter","Low revenue directly; high value as lead generation"],
]
style_sheet(ws5,H5,W5,rows5,"THE FOUR CHANNEL PLAYS THAT MATTER (rows 1-4), then the two that take longer (5-6) and the one that is marketing (7). Play 1 has the clearest public precedent - the Minconsult-Afry local-partner model - and the shortest path to a paid engagement.",height=42)

# ================= SHEET 6: gates =================
ws6=wb.create_sheet("6. Registration gates")
H6=["#","Gate","What is required (per the published notice)","Cost / time","Owner","Status for Aphelia","Why it matters"]
W6=[4,30,68,22,20,26,46]
rows6=[
 [1,"MOF consultancy registration - field code 341001 Energy Management Studies","MOF registration for consultancy services under the specified field code. For 341001 the Energy Commission endorsement is referenced in practitioner guidance","Weeks to months; company secretary handles","Company secretary / R","Unknown - check","Without this Aphelia cannot be awarded a government consultancy contract, even as a named partner in some cases"],
 [2,"MOF consultancy registration - field code 340103 Economic Studies","Alternative acceptable code in the same Energy Commission notice","As above","Company secretary","Unknown - check","The Energy Commission accepts either 340103 or 341001, so one registration can cover both doors"],
 [3,"MOF consultancy registration - field code 341002 Green Technology Studies","Green technology studies code, referenced in MOF field-code guidance","As above","Company secretary","Unknown - check","Relevant to SBSP and sustainability scopes; cheap to add alongside"],
 [4,"Minimum total equity","At least RM200,000 total equity or equivalent, per the Energy Commission's competitive gas market study notice (ST/PRL/T-03/2026)","Existing balance sheet","CFO","Check","A hard pass/fail filter that catches small firms out"],
 [5,"Permanent staff and owner CVs","Practitioner guidance on MOF consultant registration references CVs of owners and at least three permanent staff, plus paid-up capital requirements per field code","Existing","R","Check","Registration is staff-dependent, which favours firms with a bench"],
 [6,"Energy Commission vendor/tender portal registration","Register on the ST procurement portal and monitor the sourcing page for tender notices","Days","BD","Not done","The tenders are published there with full requirements and deadlines"],
 [7,"ePerolehan supplier registration","Government e-procurement registration; consultancy notices sit under code 34 Perkhidmatan Perunding Bukan Fizikal","Days to weeks","BD / company secretary","Not done","Live consultancy notices were visible in early December 2026 closing within the week - the channel is active"],
 [8,"ADB Consultant Management System","Register as a firm and as an individual consultant; ADB now has a resident Malaysia office (opened Sep 2026)","Days; free","BD","Not done","The individual-consultant route is open even without firm track record"],
 [9,"PETRONAS and TNB vendor registration","Separate vendor registration with each GLC; 12-24 month typical lead to first award","Months to years","BD","Not started","Necessary for the biggest cheques, but too slow to be the first move"],
 [10,"Evidence of a study above a value threshold","The Energy Commission's IBR consultancy notice references a value of more than RM1 million","Track record","R","None yet","This is the real barrier. It is why play 1 (subcontracting) comes first - it manufactures the track record"],
]
style_sheet(ws6,H6,W6,rows6,"THE UNGLAMOROUS SHEET THAT DECIDES EVERYTHING. Rows 1-5 are administrative and cheap; find out the current status this week. Row 10 is the one that cannot be bought - and it is the argument for subcontracting first.",height=42)

# ================= SHEET 7: evidence =================
ws7=wb.create_sheet("7. Evidence log")
H7=["ID","Claim","Source","Date","Confidence","Note"]
rows7=[
 ["E01","Energy Commission tendered 'Appointment of Consultant for Development of a Competitive Gas Market Structure for Peninsular Malaysia Study', tender ST/PRL/T-03/2026, issued 6 May 2026, deadline 28 May 2026","st.gov.my sourcing page and the tender PDF ST-PRL-T-03-2026.pdf","2026-05-06","High","Requires MOF consultancy field code 340103 or 341001"],
 ["E02","Same notice: company must have total equity of at least RM200,000 or equivalent","ST-PRL-T-03-2026.pdf","2026-05-06","High","Hard eligibility filter"],
 ["E03","Energy Commission tendered 'Consultancy Services for Incentive-Based Regulation (IBR) Framework Enhancement, Benchmarking, Cost Allocation, Performance and Regulatory Audit, and Electricity Tariff Review', referencing a value of more than RM1 million","st.gov.my tender PDF, Sep 2026","2026-09-04","High","Shows the size and the recurring nature of the regulator's consulting spend"],
 ["E04","Historic Energy Commission appointments for CCGT competitive bidding: PwC Advisory Services as financial adviser, Sinclair Knight Merz as technical adviser, Christopher Lee & Co as legal adviser","st.gov.my sourcing page, The Competitive Bidding Exercise for the New Combined-Cycle Power Plants","2012","High","Proof the regulator buys advisers in separate, named seats"],
 ["E05","TNB and PETRONAS appointed Black & Veatch to conduct the green hydrogen commercialisation feasibility study, announced 5-6 Jun 2024, following their JFSA of 1 Aug 2023","businesswire.com; etn.news; southeastasiainfra.com; theedgemalaysia.com","2024-06-05","High","Joint GLC study, foreign prime, no local prime"],
 ["E06","PETRONAS awarded Xodus the conceptual engineering design for its first complete CCS project, Kasawari","oilfieldtechnology.com","2021-08-11","High",""],
 ["E07","RINA awarded the FEED contract for PETRONAS' flagship CCS project","assafinaonline.com","2025-10-22","High",""],
 ["E08","Petrofac-RNZ won a five-year multi-discipline consulting services contract with PETRONAS","oilandgasmiddleeast.com","2014-01-09","Medium","Older but shows the frame-contract pattern"],
 ["E09","PETRONAS appointed Dato' Seri TPr Dr Maimunah Mohd Sharif as Property Advisor from 17 Nov 2025","petronas.com media release","2025-11-13","High","Precedent for appointing named individuals as advisors - directly relevant to an advisory-seat product"],
 ["E10","EPU commissioned ISIS Malaysia to prepare energy policies to 2020 (national energy policy study)","isis.org.my/consultancy","-","High","Policy institute as ministry consultant"],
 ["E11","MPRC appointed by the Ministry of Economy (then EPU) in 2021 to conduct a study as part of 12MP development studies","mprc.gov.my/advisory-advocacy","2021","High",""],
 ["E12","Ministry of Finance appointed Alton Aviation Consultancy to assess AirAsia's funding requirements","consultancy.asia","2026-09-09","High","★ A small specialist boutique hired by a ministry for a narrow question"],
 ["E13","ACE AIMS III Phase 3: lead authors in-house; an earlier draft was prepared by the consulting team from DNV and Delphos; a parallel phase credits Ricardo PLC","aseanenergy.org publication downloads","2026-04-13 and 2026-04-29","High","ACE names external teams in the document"],
 ["E14","ACE regional SESA study facilitated by consultants from CIERA Group, in association with PT Hatfield Indonesia, DDA International Consulting and Novirianti & Associates","aseanenergy.org","-","High","Consortium model"],
 ["E15","ADB appointed Synergy Consulting as financial, economic and commercial expert for utility-scale solar; ADB opened a Malaysia office Sep 2026","synergyconsultingifa.com; eqmagpro.com","2019-09-27; 2026-09-25","High",""],
 ["E16","Poyry (now AFRY) won owner's engineer services for the Track 4A 1.4GW CCGT and was assisted by its local partner Minconsult Sdn Bhd","globenewswire.com; afry.com project page","2018-01-05","High","★ The local-partner model, stated explicitly by the prime"],
 ["E17","HSS Integrated appointed PMC for the EPCC of a 10.06 MW data centre in Bagan Datuk, Perak, USD5.38m services scope","mordorintelligence.com Malaysia construction consulting market report","2026-11-26","Medium","Secondary source - verify before citing to a client"],
 ["E18","JLG and Mitsui signed an MoU in Dec 2026 to conduct a joint feasibility study for a hyperscale data centre and solar farm in Johor (STeP)","datacenterdynamics.com","2026-12-01","High","Live buyer signal for both X1 and X6"],
 ["E19","UK PACT 2.0 launched 11 Dec 2025 with GBP1.4 million for Malaysia; phase 1 (2020-2023) funded 5 projects including Forever Sabah's off-grid community renewable energy work","ukpact.co.uk; argusmedia.com; nres.gov.my","2025-12-11","High",""],
 ["E20","SEDA Malaysia entrusted by PETRA to develop and update the National Renewable Energy Policy and Action Plan, including a technical assistance appointment","solarquarter.com ToR document","2024-07-24","Medium","ToR document; verify current status"],
 ["E21","MOF consultancy field codes include 340103 Economic Studies, 341001 Energy Management Studies and 341002 Green Technology Studies; practitioner guidance cites Energy Commission endorsement for 341001, CVs of owners, at least three permanent staff and per-code capital requirements","mishu.my MOF consultant registration guides; eperolehan.gov.my category code listing","2026-11-16","Medium","Practitioner guidance, not the MOF rulebook - confirm with MOF before relying on it"],
 ["E22","ePerolehan consultancy notices sit under code 34 Perkhidmatan Perunding Bukan Fizikal; live notices dated 4-5 Dec 2026 closing 8-11 Dec 2026 were visible on the listing","eperolehan.gov.my quotation/tender notice listing","2026-12-05","High","The channel is active right now; contents of those specific notices were not read"],
 ["E23","Treasury MyProcurement publishes an archive of tender results including the Perkhidmatan Perunding category","myprocurement.treasury.gov.my (fetch blocked by proxy)","2026-12-06","Medium","EXISTS BUT UNREAD - the single best dataset for future mining. Try again from a normal browser"],
 ["E24","METHOD: public tender notices, company releases, report credits and trade press only. No gated sources, no broker data, no contact harvesting. No consultancy fee, rate or margin in this workbook is verified - all are hypotheses","This workbook","2026-12-06","High",""],
]
style_sheet(ws7,H7,[6,74,52,20,12,56],rows7,"EVIDENCE LOG. E23 is worth re-attempting: if the Treasury archive is readable, it turns this from a judgement call into a ranked list of every consultancy award in the country. E17 and E21 need verification before you cite them externally.",height=42)

for s in wb.worksheets: s.sheet_view.showGridLines=False
ws2.sheet_properties.tabColor=GREEN; ws3.sheet_properties.tabColor="9DC3E6"
ws4.sheet_properties.tabColor=TEAL; ws5.sheet_properties.tabColor=AMBER
ws6.sheet_properties.tabColor="F4B183"

wb.save("/workspace/aphelia-sbsp-pipeline/aphelia-who-buys-studies-v1.xlsx")
print("saved")
