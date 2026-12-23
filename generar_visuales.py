"""Regenerate publication-ready graphics from the aggregate dataset.

Python 3.12 + Pillow. No individual records or network access required.
"""
import json
import os
from decimal import Decimal
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "exposicion.json").read_text(encoding="utf-8"))
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
FONT_DIR = Path(os.environ.get("PEP_FONT_DIR", r"C:\Windows\Fonts"))
BG = "#101827"
PANEL = "#182438"
LINE = "#2D405B"
FG = "#F1F5F9"
MUTED = "#A2B5D0"
LIGHT = "#93C5FD"
BLUE = "#426BA8"
SLATE = "#334155"
W = 1320

def font(size, bold=False):
    return ImageFont.truetype(str(FONT_DIR / ("segoeuib.ttf" if bold else "segoeui.ttf")), size)

def canvas(height):
    im = Image.new("RGB", (W, height), BG)
    return im, ImageDraw.Draw(im)

def txt(d, xy, value, size=26, color=FG, bold=False, anchor=None):
    d.text(xy, str(value), font=font(size, bold), fill=color, anchor=anchor)

def box(d, coordinates, color=PANEL, outline=LINE, radius=18):
    d.rounded_rectangle(coordinates, radius=radius, fill=color, outline=outline, width=2)

def n(value):
    return f"{value:,}".replace(",", ".")

def pct(value, total):
    return "< 0,1 %" if 0 < 100 * value / total < 0.1 else f"{100 * value / total:.1f}".replace(".", ",") + " %"

def foot(d, y, source):
    d.line((52, y-14, 1268, y-14), fill=LINE, width=2)
    txt(d, (52, y), source, 20, MUTED)

def save(im, filename):
    im.save(OUT / filename, optimize=True)

# 1. Executive evidence: exact mutually exclusive document-coverage categories.
total = DATA["filas"]
salary = DATA["filas_con_referencia"]
hon = DATA["honorarios"]["filas_pep"]
pending = DATA["pendientes"]
assert salary + hon + pending == total
im, d = canvas(660)
txt(d, (52, 35), "PEP URUGUAY  /  INFORME DE RESULTADOS", 23, LIGHT, True)
txt(d, (52, 89), "Radiografía de los cargos públicos", 48, FG, True)
txt(d, (52, 155), "Listado oficial de SENACLAFT · corte 10/12/2026", 27, MUTED)
for x, label, value, sub in [
    (52, "Registros analizados", n(total), "Fuente oficial"),
    (467, "Caracterizados", n(salary+hon), "Referencia o régimen"),
    (882, "Cobertura documental", pct(salary+hon,total), "No implica vigencia del cargo"),
]:
    box(d, (x, 220, x+386, 389))
    txt(d,(x+23,240),label,23,MUTED)
    txt(d,(x+23,275),value,61,LIGHT,True)
    txt(d,(x+23,352),sub,21,MUTED)
txt(d,(52,420),"Composición de la cobertura",25,FG,True)
x=52
for val,c in [(salary,LIGHT),(hon,BLUE),(pending,SLATE)]:
    end=x+round(1216*val/total)
    d.rectangle((x,465,min(end,1268),505),fill=c)
    x=end
for x, label, val, c in [(52,"Referencia salarial",salary,LIGHT),(467,"Régimen honorario",hon,BLUE),(882,"Sin caracterizar",pending,SLATE)]:
    d.rounded_rectangle((x,528,x+18,546),radius=3,fill=c)
    txt(d,(x+30,518),label,24,FG,True)
    txt(d,(x+30,549),f"{n(val)} · {pct(val,total)}",23,MUTED)
foot(d,612,"Fuente: SENACLAFT + documentos oficiales de remuneraciones y régimen de cargos.")
save(im,"resumen-ejecutivo.png")

# 2. Functional concentration: display every family, with absolute counts.
families=DATA["familias"]
im,d=canvas(845)
top2=sum(v for _,v in families[:2])
txt(d,(52,35),"ESTRUCTURA INSTITUCIONAL",23,LIGHT,True)
txt(d,(52,87),f"{pct(top2,total)} en dos familias de cargos",47,FG,True)
txt(d,(52,150),"Dirección y conducción institucional + autoridades territoriales.",26,MUTED)
maxv=max(v for _,v in families)
for i,(label,v) in enumerate(families):
    y=217+58*i
    txt(d,(52,y+8),label,24,FG, i<2)
    box(d,(490,y+9,1060,y+33),SLATE,SLATE,6)
    length=max(2,round(570*v/maxv))
    d.rounded_rectangle((490,y+9,490+length,y+33),radius=4,fill=LIGHT if i<2 else BLUE)
    txt(d,(1268,y+2),f"{n(v)}  ·  {pct(v,total)}",25,LIGHT if i<2 else MUTED,i<2,anchor="rt")
foot(d,772,"Fuente: listado SENACLAFT · familias descriptivas por organismo y denominación del cargo.")
txt(d,(52,797),"No es un organigrama jurídico ni una clasificación de riesgo.",18,MUTED)
save(im,"distribucion-funcional.png")

# 3. One consistent nominal pay scale, not a ranking of identifiable persons.
refs=[r for r in DATA["referencias"] if r["fuente"]=="fgn"]
assert len(refs)==7
refs.sort(key=lambda r:Decimal(r["referencia_uyu"]))
total_refs=sum(r["filas_pep"] for r in refs)
im,d=canvas(800)
txt(d,(52,35),"REMUNERACIONES PÚBLICAS  /  FISCALÍA GENERAL DE LA NACIÓN",22,LIGHT,True)
txt(d,(52,85),"Escala nominal por cargo",48,FG,True)
txt(d,(52,151),f"{n(total_refs)} registros con referencia documentada · enero 2026",27,MUTED)
txt(d,(52,220),"Denominación",21,MUTED,True)
txt(d,(1060,220),"UYU nominal / mes",21,MUTED,True,anchor="rt")
txt(d,(1268,220),"Registros PEP",21,MUTED,True,anchor="rt")
mx=max(Decimal(x["referencia_uyu"]) for x in refs)
for i,r in enumerate(refs):
    y=265+60*i
    val=Decimal(r["referencia_uyu"])
    txt(d,(52,y+9),r["cargo"],24,FG)
    d.rounded_rectangle((445,y+16,805,y+36),radius=5,fill=SLATE)
    d.rounded_rectangle((445,y+16,445+round(360*val/mx),y+36),radius=5,fill=BLUE)
    txt(d,(1060,y+7),"$ "+n(int(val)),26,LIGHT,True,anchor="rt")
    txt(d,(1268,y+7),n(r["filas_pep"]),26,FG,False,anchor="rt")
foot(d,710,"Fuente: FGN · Escala de Retribuciones Nominales, 01/01/2026.")
txt(d,(52,739),"Referencias del cargo, no ingresos efectivos ni titulares vigentes.",20,MUTED)
save(im,"escala-fiscalia.png")
