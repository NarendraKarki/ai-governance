"""Build CHECKLIST.md, SOURCES.md, REGULATORY_MAP.md and the Excel workbook
from the CSV files in ../data. Run: python3 tools/build.py (from pqc-migration)."""
import csv, os, sys
from collections import OrderedDict
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(n):
    with open(os.path.join(ROOT, "data", n), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))
controls, sources, regmap = rd("controls.csv"), rd("sources.csv"), rd("regulatory_map.csv")
VERSION, DATE = "1.0", "1 December 2026"
TIER = {"1": "Foundation", "2": "Core", "3": "Advanced"}
STATUSES = ["Not started", "In progress", "Complete", "Exception approved", "Not applicable"]
VER = {"A": "A - primary text read", "B": "B - primary located, key facts read from published text, corroborated",
       "C": "C - secondary only; open the primary before external publication"}
domains = OrderedDict()
for c in controls: domains.setdefault(c["Domain"], []).append(c)

# ---- Markdown
md = ["# Post-quantum cryptography migration checklist for financial institutions", "",
      f"Version {VERSION}, {DATE}. {len(controls)} controls in {len(domains)} domains.", "",
      "Tick a box only when the evidence named in the row exists and has been reviewed. "
      "Tier 1 is Foundation, 2 is Core, 3 is Advanced. Source IDs are explained in [SOURCES.md](SOURCES.md); "
      "`Practice` means good practice with no single regulator source.", "",
      "A planning aid, not legal or regulatory advice. See the [README](README.md).", ""]
for d, rows in domains.items():
    md += [f"## {d}", ""]
    for r in rows:
        md.append(f"- [ ] **{r['ID']}** (Tier {r['Tier']}, phase {r['G7 phase']}) {r['Control']}  ")
        md.append(f"  Evidence: {r['Evidence to collect']} Basis: {r['Basis']}")
    md.append("")
open(os.path.join(ROOT, "CHECKLIST.md"), "w", encoding="utf-8").write("\n".join(md))

sm = ["# Source register", "",
      "Every expectation in the checklist traces to a source below or is marked `Practice`.", "",
      "Verification grades:", ""] + [f"- **{k}**: {v}" for k, v in VER.items()] + ["",
      "| ID | Document | Issuer | Date | Grade | What this edition relies on |", "|---|---|---|---|---|---|"]
for s in sources:
    link = f"[{s['Document']}]({s['URL']})" if s["URL"] else f"{s['Document']} (primary URL to be added)"
    sm.append(f"| {s['ID']} | {link} | {s['Issuer']} | {s['Date']} | {s['Verification']} | {s['What this edition relies on']} |")
sm += ["", "Grades B and C mean dates and wording must be confirmed against the primary document before this checklist is published outside the author's organisation.", ""]
open(os.path.join(ROOT, "SOURCES.md"), "w", encoding="utf-8").write("\n".join(sm))

rm = ["# Regulatory map", "", "Dates and expectations by jurisdiction, as at " + DATE + ". Most instruments are guidance, not law. Confirm against the source and your own regulator.", "",
      "| Jurisdiction | Body | Document and date | Date or expectation | Status of the instrument | Source |", "|---|---|---|---|---|---|"]
for r in regmap:
    rm.append("| " + " | ".join(r[k] for k in ["Jurisdiction","Body","Document and date","Date or expectation","Status of the instrument","Source"]) + " |")
rm.append("")
open(os.path.join(ROOT, "REGULATORY_MAP.md"), "w", encoding="utf-8").write("\n".join(rm))

# ---- Excel
FONT = "Arial"
navy, teal, grey = "1F2A44", "1B7F8C", "F2F4F7"
hdr_font = Font(name=FONT, bold=True, color="FFFFFF", size=10)
hdr_fill = PatternFill("solid", fgColor=navy)
body = Font(name=FONT, size=10)
thin = Side(style="thin", color="D0D5DD"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")
wb = Workbook()

ws = wb.active; ws.title = "Read me"
lines = [("Post-quantum cryptography migration checklist for financial institutions", Font(name=FONT, bold=True, size=16, color=navy)),
 (f"Version {VERSION}, {DATE}", body), ("", body),
 ("How to use", Font(name=FONT, bold=True, size=11, color=teal)),
 ("1. Go to the Checklist sheet. Fill the yellow columns: Owner, Status, Target date, Evidence link, Notes.", body),
 ("2. Status has a drop-down. Use Complete only when the evidence in column F exists and has been reviewed.", body),
 ("3. The Progress sheet recalculates from the Status column. Nothing there is typed by hand.", body),
 ("4. Section CLS (closure) is the test of migration complete. All CLS rows must be Complete before sign-off.", body),
 ("5. Source IDs (S01 and so on) are listed on the Sources sheet with a verification grade.", body), ("", body),
 ("Tiers: 1 Foundation, 2 Core, 3 Advanced. Phases follow the G7 Cyber Expert Group roadmap (source S06).", body),
 ("This is a planning aid, not legal or regulatory advice. Most instruments cited are guidance. Confirm against your own regulator.", body), ("", body),
 ("Licence: Creative Commons Attribution 4.0 International (see the repository LICENSE.md).", body)]
for i, (t, f) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = Alignment(wrap_text=True, vertical="top")
ws.column_dimensions["A"].width = 120; ws.sheet_view.showGridLines = False

ck = wb.create_sheet("Checklist")
H = ["ID","Domain","Tier","G7 phase","Control","Evidence to collect","Basis","Owner","Status","Target date","Evidence link","Notes"]
for j, h in enumerate(H, 1):
    c = ck.cell(row=1, column=j, value=h); c.font = hdr_font; c.fill = hdr_fill; c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = box
yellow = PatternFill("solid", fgColor="FFF8D6")
for i, r in enumerate(controls, 2):
    vals = [r["ID"], r["Domain"], int(r["Tier"]), r["G7 phase"], r["Control"], r["Evidence to collect"], r["Basis"], None, "Not started", None, None, None]
    for j, v in enumerate(vals, 1):
        c = ck.cell(row=i, column=j, value=v); c.font = Font(name=FONT, size=10, color="0000FF" if j == 9 else "000000"); c.alignment = wrap; c.border = box
        if j >= 8: c.fill = yellow
    ck.cell(row=i, column=10).number_format = "yyyy-mm-dd"
last = len(controls) + 1
for col, w in zip("ABCDEFGHIJKL", [9, 26, 6, 22, 60, 36, 16, 16, 18, 12, 24, 30]): ck.column_dimensions[col].width = w
ck.freeze_panes = "C2"; ck.auto_filter.ref = f"A1:L{last}"
dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=False); ck.add_data_validation(dv); dv.add(f"I2:I{last}")
dvd = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True, error="Enter a valid date"); ck.add_data_validation(dvd); dvd.add(f"J2:J{last}")
ck.conditional_formatting.add(f"I2:I{last}", CellIsRule(operator="equal", formula=['"Complete"'], fill=PatternFill("solid", bgColor="C6EFCE")))
ck.conditional_formatting.add(f"I2:I{last}", CellIsRule(operator="equal", formula=['"In progress"'], fill=PatternFill("solid", bgColor="FFEB9C")))
ck.conditional_formatting.add(f"I2:I{last}", CellIsRule(operator="equal", formula=['"Exception approved"'], fill=PatternFill("solid", bgColor="F8CBAD")))
ck.conditional_formatting.add(f"J2:J{last}", FormulaRule(formula=[f'AND(J2<>"",J2<TODAY(),I2<>"Complete",I2<>"Not applicable")'], font=Font(color="C00000", bold=True)))
ck.page_setup.orientation = "landscape"; ck.page_setup.fitToWidth = 1; ck.page_setup.fitToHeight = 0; ck.sheet_properties.pageSetUpPr.fitToPage = True
ck.print_title_rows = "1:1"

pg = wb.create_sheet("Progress")
ph = ["Domain", "Controls", "Complete", "In progress", "Not started", "Exception approved", "Not applicable", "% complete (excl. N/A)"]
for j, h in enumerate(ph, 1):
    c = pg.cell(row=1, column=j, value=h); c.font = hdr_font; c.fill = hdr_fill; c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = box
rng = lambda col: f"Checklist!${col}$2:${col}${last}"
for i, d in enumerate(domains, 2):
    pg.cell(row=i, column=1, value=d)
    pg.cell(row=i, column=2, value=f'=COUNTIF({rng("B")},A{i})')
    for j, s in enumerate(["Complete","In progress","Not started","Exception approved","Not applicable"], 3):
        pg.cell(row=i, column=j, value=f'=COUNTIFS({rng("B")},$A{i},{rng("I")},"{s}")')
    pg.cell(row=i, column=8, value=f'=IF(B{i}-G{i}=0,0,C{i}/(B{i}-G{i}))').number_format = "0%"
t = len(domains) + 2
pg.cell(row=t, column=1, value="Total")
for j in range(2, 8): pg.cell(row=t, column=j, value=f"=SUM({get_column_letter(j)}2:{get_column_letter(j)}{t-1})")
pg.cell(row=t, column=8, value=f"=IF(B{t}-G{t}=0,0,C{t}/(B{t}-G{t}))").number_format = "0%"
for row in pg.iter_rows(min_row=2, max_row=t):
    for c in row: c.font = Font(name=FONT, size=10, bold=(c.row == t)); c.border = box; c.alignment = Alignment(vertical="top", wrap_text=True)
pg.cell(row=t+2, column=1, value="Migration complete test").font = Font(name=FONT, bold=True, size=11, color=teal)
pg.cell(row=t+3, column=1, value="Closure controls (CLS) complete").font = body
pg.cell(row=t+3, column=2, value=f'=COUNTIFS({rng("B")},"Migration complete: closure and sign-off",{rng("I")},"Complete")')
pg.cell(row=t+4, column=1, value="Closure controls (CLS) total").font = body
pg.cell(row=t+4, column=2, value=f'=COUNTIF({rng("B")},"Migration complete: closure and sign-off")')
pg.cell(row=t+5, column=1, value="Ready for sign-off").font = Font(name=FONT, bold=True, size=10)
pg.cell(row=t+5, column=2, value=f'=IF(B{t+3}=B{t+4},"Yes","No")').font = Font(name=FONT, bold=True, size=10)
for r in (t+3, t+4): pg.cell(row=r, column=2).font = body
pg.column_dimensions["A"].width = 42
for col in "BCDEFGH": pg.column_dimensions[col].width = 16
pg.row_dimensions[1].height = 30

rg = wb.create_sheet("Regulatory map")
RH = ["Jurisdiction","Body","Document and date","Date or expectation","Status of the instrument","Source"]
for j, h in enumerate(RH, 1):
    c = rg.cell(row=1, column=j, value=h); c.font = hdr_font; c.fill = hdr_fill; c.border = box
for i, r in enumerate(regmap, 2):
    for j, h in enumerate(RH, 1):
        c = rg.cell(row=i, column=j, value=r[h]); c.font = body; c.alignment = wrap; c.border = box
for col, w in zip("ABCDEF", [24, 26, 34, 50, 46, 12]): rg.column_dimensions[col].width = w
rg.freeze_panes = "A2"

sg = wb.create_sheet("Sources")
SH = ["ID","Document","Issuer","Date","URL","Grade","What this edition relies on"]
for j, h in enumerate(SH, 1):
    c = sg.cell(row=1, column=j, value=h); c.font = hdr_font; c.fill = hdr_fill; c.border = box
for i, s in enumerate(sources, 2):
    for j, v in enumerate([s["ID"], s["Document"], s["Issuer"], s["Date"], s["URL"], s["Verification"], s["What this edition relies on"]], 1):
        c = sg.cell(row=i, column=j, value=v); c.font = body; c.alignment = wrap; c.border = box
n = len(sources) + 3
sg.cell(row=n, column=1, value="Grades").font = Font(name=FONT, bold=True, size=10)
for k, (g, txt) in enumerate(VER.items(), 1):
    sg.cell(row=n+k, column=1, value=g).font = body; sg.cell(row=n+k, column=2, value=txt).font = body
for col, w in zip("ABCDEFG", [6, 50, 26, 22, 50, 8, 70]): sg.column_dimensions[col].width = w
sg.freeze_panes = "A2"
wb.save(os.path.join(ROOT, "PQC_Migration_Checklist.xlsx"))
print("built", len(controls), "controls")
