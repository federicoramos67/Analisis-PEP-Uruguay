import json,sys
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
p=Path(sys.argv[1]);d=json.loads((p/'exposicion.json').read_text(encoding='utf8'))
c=Canvas(str(p/'informe.pdf'),pagesize=A4,invariant=1)
W,H=A4;bg=HexColor('#101827');fg=HexColor('#F1F5F9');accent=HexColor('#93C5FD');muted=HexColor('#A2B5D0');blue=HexColor('#426BA8')
def t(x,y,s,size=12,color=fg,b=False):
    c.setFillColor(color);c.setFont('Helvetica-Bold' if b else 'Helvetica',size);c.drawString(x,y,s)
def para(y,s,size=10):
    for line in simpleSplit(s,'Helvetica',size,W-88):t(44,y,line,size,muted);y-=size+4
    return y
def num(n):return f'{n:,}'.replace(',','.')
c.setFillColor(bg);c.rect(0,0,W,H,fill=1,stroke=0)
t(44,H-48,'FEDE FACTORY / DATA INTELLIGENCE',10,accent,True)
t(44,H-99,'PEP Uruguay',44,fg,True)
t(44,H-124,'Exposición institucional y remuneraciones públicas',15,muted)
t(44,H-166,num(d['filas']),44,accent,True)
t(44,H-187,'registros analizados',11)
t(260,H-166,num(d['filas_con_referencia']),44,accent,True)
t(260,H-187,'filas con referencia salarial ('+f"{100*d['filas_con_referencia']/d['filas']:.2f}".replace('.',',')+' %)',11)
t(44,H-229,'Familias funcionales',17,fg,True)
y=H-254
for name,n in d['familias']:
    t(44,y,name,10);t(500,y,num(n),10,accent,True)
    c.setFillColor(blue);c.rect(44,y-10,440*n/d['familias'][0][1],5,fill=1,stroke=0);y-=26
y-=12;t(44,y,'Cobertura y límites',17,fg,True);y-=23
y=para(y,f"{num(d['sin_referencia'])} filas sin cruce salarial. Se vinculan denominaciones de cargos con escalas públicas de Presidencia, MTSS y Poder Judicial; no se atribuyen ingresos reales a personas.")
y-=6;y=para(y,'Las escalas judiciales corresponden a distintos regímenes y fechas. La lista PEP incluye cargos anteriores; su condición no indica actividad ilícita. No se analizan movimientos bancarios.')
y-=5;t(44,y,'Fuentes y reproducción',13,fg,True);y-=19
para(y,'SENACLAFT: fecha del CSV '+(d['fecha_recurso'] or 'sin confirmar')+'. Documentos de remuneración de 2026. Referencias, alias y huella del CSV en el tablero y el repositorio.')
t(44,30,'federicoramos67.github.io/Analisis-PEP-Uruguay/',10,accent)
c.linkURL('https://federicoramos67.github.io/Analisis-PEP-Uruguay/',(44,25,340,45),relative=0)
c.showPage();c.save()
