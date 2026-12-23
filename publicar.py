"""Render aggregate-only executive deliverables from the SQL analysis."""
import argparse, json, html
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit

def render(data, out):
    esc=html.escape
    m=data['simulacion']['evaluacion_metricas']
    n=data['actual']; old=data['historico']; t=data['simulacion']['umbral']
    groups=data['grupos']; changes=data['cambios'][:10]
    bars=''.join(f'<div class="bar"><div>{esc(g)} <b>{v:,}</b></div><span style="width:{100*v/max(x[1] for x in groups):.2f}%"></span></div>' for g,v in groups)
    rows=''.join(f'<tr><td>{esc(g)}</td><td>{o:,}</td><td>{a:,}</td><td>{d:+,}</td></tr>' for g,o,a,d in changes)
    page=f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PEP Uruguay | Laboratorio</title>
    <style>*{{box-sizing:border-box}}body{{margin:0;background:#101917;color:#e5ebdf;font:16px/1.55 system-ui,sans-serif}}main{{max-width:1040px;margin:auto;padding:56px 24px}}a{{color:#b5e37c}}header{{border-bottom:1px solid #354b42;padding-bottom:24px}}h1{{font-size:clamp(32px,6vw,64px);line-height:1.05;letter-spacing:-.04em;margin:20px 0}}h2{{letter-spacing:-.025em}}small,.muted{{color:#a8bcb0}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}}article{{background:#1b2a24;border:1px solid #3a5145;border-radius:14px;padding:20px}}article strong{{display:block;color:#b5e37c;font-size:34px}}section{{margin:38px 0}}.bar{{margin:16px 0}}.bar b{{float:right}}.bar span{{display:block;background:#b5e37c;height:9px;border-radius:3px;margin-top:6px}}table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{padding:11px;border-bottom:1px solid #354b42;text-align:right}}td:first-child,th:first-child{{text-align:left}}.scroll{{overflow:auto}}footer{{border-top:1px solid #354b42;padding:20px 0}}.note{{border-left:3px solid #b5e37c;padding-left:14px}}</style></head>
    <body><main><header><a href="index.html">← Tablero principal</a><p class="muted">FEDE FACTORY / LABORATORIO DE DATOS</p><h1>Exposición política<br>en Uruguay</h1><p>Distribución institucional, comparación de archivos y evaluación sintética independiente.</p><p class="muted">Recurso oficial: última modificación informada {esc(data['fecha_recurso'])}</p></header>
    <section class="grid"><article><small>Registros del listado</small><strong>{n:,}</strong></article><article><small>Archivo histórico</small><strong>{old:,}</strong></article><article><small>Grupos por reglas textuales</small><strong>{len(groups)}</strong></article></section>
    <section><h2>Distribución por familias de etiquetas</h2>{bars}<p class="muted">Clasificación por prefijos y coincidencias exactas; no equivale a una taxonomía jurídica ni a plantillas de personal.</p></section>
    <section><h2>Comparación de dos archivos</h2><p class="note">El archivo de {old:,} filas se archivó en Git el {esc(data['fecha_historico'])}; su fecha de corte oficial no está confirmada. Las diferencias no prueban crecimiento ni altas o bajas individuales.</p><div class="scroll"><table><thead><tr><th>Etiqueta normalizada</th><th>Archivo</th><th>Actual</th><th>Diferencia</th></tr></thead><tbody>{rows}</tbody></table></div><small>10 mayores diferencias absolutas; se conserva el conjunto completo en analisis.json.</small></section>
    <section><h2>Laboratorio de alertas | datos ficticios</h2><p>2.000 observaciones para ajustar el umbral ({t:.2f}); evaluación independiente con 4.000 observaciones, eventos artificiales y distribuciones solapadas.</p><div class="grid"><article><small>Precisión</small><strong>{m['precision']:.1%}</strong></article><article><small>Sensibilidad</small><strong>{m['recall']:.1%}</strong></article><article><small>F1</small><strong>{m['f1']:.3f}</strong></article></div><p>Verdaderos positivos: {m['tp']}; falsas alertas: {m['fp']}; omisiones: {m['fn']}; verdaderos negativos: {m['tn']}.</p><p class="note">No se utilizaron nombres, cédulas, instituciones ni transacciones reales para simular alertas. El experimento no valida un sistema de detección de lavado de activos.</p></section>
    <footer><a href="analisis.json">Resultados completos</a> · <a href="informe.pdf">Informe ejecutivo PDF</a> · <a href="https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/resource/fdb17214-13a8-4604-acec-b11a1c612957">Fuente SENACLAFT</a><p class="muted">La condición PEP no indica conducta ilícita.</p></footer></main></body></html>"""
    (out/'analisis.html').write_text(page,encoding='utf8')
    c=canvas.Canvas(str(out/'informe.pdf'),pagesize=A4,invariant=1)
    W,H=A4; dark=HexColor('#101917'); green=HexColor('#b5e37c'); white=HexColor('#e5ebdf'); dim=HexColor('#a8bcb0')
    def start(num, title, sub):
        c.setFillColor(dark);c.rect(0,0,W,H,fill=1,stroke=0)
        text(44,H-48,'FEDE FACTORY / PEP URUGUAY',10,green,True)
        text(44,H-96,title,32,white,True)
        text(44,H-123,sub,11,dim)
        text(44,30,'Fuente: SENACLAFT | análisis de registros, no de personas',9,dim)
        text(W-58,30,f'0{num}',10,green,True)
    def text(x,y,s,size=12,color=white,bold=False):
        c.setFillColor(color);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.drawString(x,y,s)
    def para(y,s,size=11,color=dim):
        for line in simpleSplit(s,'Helvetica',size,W-88):
            text(44,y,line,size,color);y-=size+5
        return y
    start(1,'Distribución institucional','Recurso modificado: '+data['fecha_recurso'])
    text(44,650,f'{n:,}',66,green,True);text(44,620,'registros del listado nacional',15)
    y=570
    for g,v in groups:
        text(44,y,g,12);text(W-92,y,f'{v:,}',12,green,True)
        c.setFillColor(green);c.rect(44,y-16,450*v/max(x[1] for x in groups),7,fill=1,stroke=0);y-=45
    para(205,'La condición PEP no indica actividad ilícita. Los conteos corresponden a filas; no representan tasas sobre los funcionarios de cada organismo.')
    para(140,'Clasificación descriptiva por coincidencias textuales. Las etiquetas restantes no se asignan a una familia sin validación adicional.')
    c.showPage()
    start(2,'Comparación y alertas','Dos archivos y un experimento independiente')
    text(44,670,f'{old:,}  /  {n:,}',39,green,True)
    y=para(635,'Archivo histórico: fecha de commit '+data['fecha_historico']+'; sin fecha de corte oficial confirmada. No inferir tendencias ni movimientos individuales.')
    y-=22
    text(44,y,'Mayores diferencias de filas por etiqueta',14,white,True);y-=25
    for g,o,a,d in changes[:5]:
        name=simpleSplit(g,'Helvetica',10,350)[0]
        text(44,y,name,10);text(435,y,f'{o} / {a} ({d:+})',10,green);y-=22
    y-=24;text(44,y,'Simulación: 4.000 observaciones de evaluación',15,white,True);y-=36
    text(44,y,f"{m['precision']:.1%} precisión   |   {m['recall']:.1%} sensibilidad",24,green,True);y-=30
    y=para(y,f"Umbral {t:.2f}; {m['tp']} aciertos, {m['fp']} falsas alertas, {m['fn']} omisiones, {m['tn']} verdaderos negativos.")
    y-=16;para(y,'Datos completamente ficticios. No valida un modelo operativo de prevención de lavado de activos ni permite evaluar personas reales.')
    c.showPage();c.save()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);a=p.parse_args()
    render(json.loads((a.folder/'analisis.json').read_text(encoding='utf8')),a.folder)
