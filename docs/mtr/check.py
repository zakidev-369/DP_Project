"""Validate the export package and make a blank-safe working-time worksheet."""
import csv
from zipfile import ZipFile
from pathlib import Path
from xml.etree import ElementTree as ET
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

with ZipFile("MTR_Editable_DRAFT.pptx") as deck:
    assert deck.testzip() is None
    assert len([x for x in deck.namelist() if x.startswith("ppt/slides/slide") and x.endswith(".xml")])==10
    for i in range(1,11):
        s = ET.fromstring(deck.read(f"ppt/slides/slide{i}.xml"))
        notes = ET.fromstring(deck.read(f"ppt/notesSlides/notesSlide{i}.xml"))
        assert len(" ".join(notes.itertext()))>140
        print(i, " ".join(s.itertext())[:90])
    assert any(x.startswith("ppt/media/") for x in deck.namelist())
for material in ("slides","report"):
    t=Path("evidence/"+material+".txt").read_text()
    assert "Zaki" in t and "Akbar" in t
    print(material, [len(p.strip()) for p in t.split(chr(12)) if p.strip()])
wb=Workbook()
ws=wb.active
ws.title="MTR effort"
with open("progress.csv",encoding="utf8") as f:
    for i,row in enumerate(csv.reader(f),1):
        if i>1:
            row[0]=int(row[0])
            row[3]=int(row[3])
            row[4]=float(row[4]) if row[4] else None
            row[5]=f'=IF(ISNUMBER(E{i}),E{i}-D{i},"")'
        ws.append(row)
ws.append(["Total",None,None,"=SUM(D2:D7)",'=IF(COUNT(E2:E7)=6,SUM(E2:E7),"Pending")','=IF(ISNUMBER(E8),E8-D8,"Pending")'])
ws.freeze_panes="D2"
ws.auto_filter.ref="A1:J7"
for col,width in enumerate([10,16,26,15,16,17,34,41,41,46],1):
    ws.column_dimensions[get_column_letter(col)].width=width
for row in ws:
    for c in row:
        head=c.row in (1,8)
        editable=c.column in [5,8,9,10]
        c.font=Font(name="Calibri",size=11,bold=head,color="FFFFFF" if head else "0652A5" if editable else "112B44")
        c.fill=PatternFill("solid",fgColor="0A2644" if head else "DCF6F2" if editable else "F0F5FA")
        c.alignment=Alignment(vertical="center",wrap_text=True)
    ws.row_dimensions[row[0].row].height=40
dv=DataValidation(type="decimal",operator="greaterThanOrEqual",formula1="0",allow_blank=True,showErrorMessage=True)
ws.add_data_validation(dv)
dv.add("E2:E7")
ws["A10"]="Source"
ws["B10"]="docs/pa2/G-plan.md and docs/mtr/progress.csv. Fill turquoise cells with verified work only."
ws.merge_cells("B10:J10")
ws["B11"]="Leave unknown hours blank. Variance = actual minus planned. Transfer verified totals and evidence to the report and slides."
ws.merge_cells("B11:J11")
wb.save("MTR_Effort.xlsx")
