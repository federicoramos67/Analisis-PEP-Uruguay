"""PEP Uruguay 3.0: aggregate roles joined to public remuneration references."""
import argparse,csv,hashlib,io,json,unicodedata
from collections import Counter
from pathlib import Path
from decimal import Decimal
ROOT = Path(__file__).resolve().parent
URL = "https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/resource/fdb17214-13a8-4604-acec-b11a1c612957/download/lista-actualizada-de-pep.csv"
FIELDS = ["CI", "NOMBRE", "CARGO", "ORGANISMO"]

def summarize(raw):
    rows=csv.reader(io.StringIO(raw.decode("utf-8-sig"),newline=""),strict=True)
    if next(rows,None)!=FIELDS:raise ValueError("Esquema inesperado del CSV")
    n=0;ids=set()
    for row in rows:
        if len(row)!=4:raise ValueError("Ancho de fila inválido")
        n+=1
        if row[0].strip():ids.add(row[0].strip())
    if not n:raise ValueError("CSV vacío")
    return {"filas":n,"identificadores":len(ids)}

from html import escape

def norm(s):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.upper()) if unicodedata.category(c)!='Mn').split())

P='PRESIDENCIA DE LA REPUBLICA'
M='MINISTERIO DE TRABAJO Y SEGURIDAD SOCIAL (MTSS)'
J='PODER JUDICIAL'
L='PODER LEGISLATIVO'
SOURCES={
 'presidente':{'url':'https://www.gub.uy/presidencia/sites/presidencia/files/2026-10/04%20Retribuci%C3%B3n%20Presidente%20de%20la%20Rep%C3%BAblica%202026.pdf','fecha':'2026','base':'Total de haberes, incluye gastos de representación'},
 'presidencia':{'url':'https://www.gub.uy/presidencia/sites/presidencia/files/2026-10/02%20Estructura%20salarial%20escalafones%20P%20y%20Q%202026.pdf','fecha':'2026-01','base':'Retribución de escalafones P y Q'},
 'mtss':{'url':'https://www.gub.uy/ministerio-trabajo-seguridad-social/institucional/recursos-humanos/remuneraciones-mensuales-del-inciso','fecha':'2026-04-01','base':'Total nominal mensual'},
 'judicial_alt':{'url':'https://www.poderjudicial.gub.uy/sites/default/files/2026-09/Escalaf%C3%B3n%20I%20Magistrados-%20Sin%20convenio.pdf','fecha':'2026-07-01','base':'Nominal con compensaciones, sin convenio'},
 'judicial':{'url':'https://www.poderjudicial.gub.uy/sites/default/files/2026-06/Escalaf%C3%B3n%20I%20y%20Q%20Magistrados%20y%20Particular%20Confianza%20-%20Con%20Convenio.pdf','fecha':'2026-01-01','base':'Nominal con compensaciones, escenario con convenio; no asignado a titulares'},
}
# Reviewed role aliases only. Generic roles with several possible pay grades are not linked.
REFERENCES=[
 (P,'Presidente de la República',('PRESIDENTE DE LA REPUBLICA',),'1117165.67','presidente'),
 (M,'Ministro de Estado',('MINISTRO',),'399347','mtss'),
 (M,'Subsecretario de Estado',('SUBSECRETARIO',),'339445','mtss'),
 (P,'Secretaría Nacional de Drogas',('SECRETARIO NACIONAL DE DROGAS',),'259575.48','presidencia'),
 (P,'Secretaría Nacional Antilavado',('SECRETARIO NACIONAL ANTILAVADO','SECRETARIA NACIONAL ANTILAVADO'),'259575.48','presidencia'),
 (P,'Dirección de la Agencia Reguladora de Compras Estatales',('DIRECTORA AGENCIA REGULADORA DE COMPRAS ESTATALES',),'239608.13','presidencia'),
 (P,'Dirección de la Agencia de Monitoreo y Evaluación de Políticas Públicas',('DIRECTOR AGENCIA DE MONITOREO Y EVALUACION DE POLITICAS PUBLICAS',),'239608.13','presidencia'),
 (P,'Secretaría Nacional de Ciencia y Valorización del Conocimiento',('SECRETARIA NACIONAL DE CIENCIA Y VALORIZACION DEL CONOCIMIENTO',),'239608.13','presidencia'),
 (P,'Subdirección de la Agencia Reguladora de Compras Estatales',('SUB-DIRECTORA AGENCIA REGULADORA DE COMPRAS ESTATALES',),'219640.79','presidencia'),
 (J,'Ministro de la Suprema Corte de Justicia',('MINISTRO SUPREMA CORTE DE JUSTICIA',),'476884','judicial'),
 (J,'Ministro de Tribunal de Apelaciones',('MINISTRO TRIBUNAL DE APELACIONES','MINISTRO TRIB.APELA.','MINISTRO TRIB.APELA.(SUPL)'),'370193','judicial'),
 (J,'Juez letrado (capital / interior)',('JUEZ LETRADO',),'329109','judicial'),
 (J,'Juez de paz (categorías de la escala)',('JUEZ DE PAZ',),'246943','judicial'),
 (J,'Juez de conciliación',('JUEZ DE CONCILIACION',),'246943','judicial'),
 (J,'Juez de faltas',('JUEZ DE FALTAS',),'246943','judicial'),
]
# Official institutional sources: references are for positions, not individuals.
FGN='FISCALIA GENERAL DE LA NACION'
MI='MINISTERIO DEL INTERIOR (MI)'
MINISTERIOS=(
 M,MI,'MINISTERIO DE AMBIENTE','MINISTERIO DE DEFENSA NACIONAL (MDN)',
 'MINISTERIO DE DESARROLLO SOCIAL (MIDES)','MINISTERIO DE ECONOMIA Y FINANZAS (MEF)',
 'MINISTERIO DE EDUCACION Y CULTURA (MEC)','MINISTERIO DE GANADERIA, AGRICULTURA Y PESCA (MGAP)',
 'MINISTERIO DE INDUSTRIA, ENERGIA Y MINERIA (MIEM)','MINISTERIO DE RELACIONES EXTERIORES (MRREE)',
 'MINISTERIO DE SALUD PUBLICA (MSP)','MINISTERIO DE TRANSPORTE Y OBRAS PUBLICAS (MTOP)',
 'MINISTERIO DE TURISMO','MINISTERIO DE VIVIENDA Y ORDENAMIENTO TERRITORIAL (MVOT)')
DEPARTAMENTOS=('ARTIGAS','CANELONES','CERRO LARGO','COLONIA','DURAZNO','FLORES','FLORIDA','LAVALLEJA','MALDONADO','MONTEVIDEO','PAYSANDU','RIO NEGRO','RIVERA','ROCHA','SALTO','SAN JOSE','SORIANO','TACUAREMBO','TREINTA Y TRES')
JUNTAS={'JUNTA DEPARTAMENTAL DE '+x for x in DEPARTAMENTOS}
INTENDENCIAS={'INTENDENCIA DE '+x for x in DEPARTAMENTOS}
SOURCES.update({
 'cgn':{'url':'https://www.gub.uy/ministerio-economia-finanzas/sites/ministerio-economia-finanzas/files/documentos/publicaciones/Instructivo%20N%201%20-%20Aumento%20salarial%202026.pdf#page=9','fecha':'2026-01','base':'Referencia general CGN: ministro 399347 UYU; subsecretario 85 % (redondeado a peso entero)'},
 'mi':{'url':'https://www.gub.uy/ministerio-interior/institucional/recursos-humanos/remuneraciones','fecha':'2026','base':'Escala nominal mensual del Ministerio del Interior'},
 'fgn':{'url':'https://www.gub.uy/fiscalia-general-nacion/institucional/recursos-humanos/remuneraciones/escala-retribuciones-nominales','fecha':'2026-01-01','base':'Retribución nominal mensual publicada'},
})
MIN_ALIASES=('MINISTRO','MINISTRA')
SUB_ALIASES=('SUBSECRETARIO','SUBSECRETARIA','SUB SECRETARIO')
REFERENCES=[x for x in REFERENCES if x[0]!=M]
for org in MINISTERIOS:
    src='mtss' if org==M else 'mi' if org==MI else 'cgn'
    REFERENCES.extend([(org,'Ministro de Estado',MIN_ALIASES,'399346' if org==MI else '399347',src),
        (org,'Subsecretario de Estado',SUB_ALIASES,'339444' if org==MI else '339445',src)])
REFERENCES.extend([
 (MI,'Dirección General de Secretaría',('DIRECTOR GENERAL DE SECRETARIA','DIRECTORA GENERAL DE SECRETARIA'),'279542','mi'),
 (FGN,'Fiscal letrado adscripto',('FISCAL LETRADA ADSCRIPTA','FISCAL LETRADO ADSCRIPTO'),'197367','fgn'),
 (FGN,'Fiscal letrado adjunto',('FISCAL LETRADA ADJUNTA','FISCAL LETRADO ADJUNTO'),'235853','fgn'),
 (FGN,'Fiscal letrado departamental',('FISCAL LETRADA DEPARTAMENTAL','FISCAL LETRADO DEPARTAMENTAL'),'275101','fgn'),
 (FGN,'Fiscal letrado de Montevideo',('FISCAL LETRADA DE MONTEVIDEO','FISCAL LETRADO DE MONTEVIDEO'),'353593','fgn'),
 (FGN,'Fiscal letrado suplente',('FISCAL LETRADA SUPLENTE','FISCAL LETRADO SUPLENTE'),'314347','fgn'),
 (FGN,'Prosecretaría letrada',('PROSECRETARIA LETRADA','PROSECRETARIO LETRADO'),'275101','fgn'),
 (FGN,'Secretaría general',('SECRETARIA GENERAL','SECRETARIO GENERAL'),'304585','fgn'),
])
HONORARIO='https://www.impo.com.uy/bases/constitucion/1967-1967/295'
TOCAF='https://www.impo.com.uy/bases/tocaf2012/150-2012/'
CONST='https://www.impo.com.uy/bases/constitucion/1967-1967/'
# Descriptive legal roles. No discretionary power or risk inferred from a job title.
def legal_groups(counts):
    rules=[
      ('Presidencia',lambda o,c:o==P and c=='PRESIDENTE DE LA REPUBLICA','Ordenación primaria en Presidencia; en el Ejecutivo, en acuerdo ministerial.',TOCAF+'27'),
      ('Ministerios',lambda o,c:o in MINISTERIOS and c in MIN_ALIASES,'Ordenación secundaria en su ministerio, dentro de límites legales.',TOCAF+'29'),
      ('Suprema Corte de Justicia',lambda o,c:o==J and c=='MINISTRO SUPREMA CORTE DE JUSTICIA','Ordenación primaria del órgano colegiado, no de cada miembro por separado.',TOCAF+'27'),
      ('Intendencias',lambda o,c:o in INTENDENCIAS and c in ('INTENDENTE','INTENDENTA'),'Ordenación primaria dentro de su competencia departamental.',TOCAF+'27'),
      ('Juntas departamentales',lambda o,c:o in JUNTAS and c in ('EDIL','EDILA'),'Competencias normativas y de control de la Junta como órgano; no acredita facultad individual de gasto.',CONST+'273'),
      ('Parlamento',lambda o,c:o==L and c in ('SENADOR','SENADORA','REPRESENTANTE NACIONAL','DIPUTADO','DIPUTADA'),'Competencias legislativas y de control de la Asamblea, de ejercicio colectivo.',CONST+'85'),
    ]
    return [{'grupo':label,'filas_pep':sum(n for (o,c),n in counts.items() if test(o,c)),'competencia':desc,'fuente':url} for label,test,desc,url in rules]
# Ranges cover only the published examples from two regimes at different dates.
# They are not salary bounds for a specific PEP or a single contemporaneous scale.
JUDICIAL_MIN={'Ministro de la Suprema Corte de Justicia':'433335','Ministro de Tribunal de Apelaciones':'336458',
 'Juez letrado (capital / interior)':'261764','Juez de paz (categorías de la escala)':'132457',
 'Juez de conciliación':'224416','Juez de faltas':'224416'}
# National descriptive role families, not ordinal risk levels.
def family(org,c):
    if not c:return 'Cargo no informado'
    if c in {'EDIL','EDILA','ALCALDE','ALCALDESA','INTENDENTE','INTENDENTA','CONCEJAL','CONCEJALA','CONCEJAL MUNICIPAL'}:return 'Autoridades territoriales'
    if org==L and c in {'SENADOR','SENADORA','REPRESENTANTE NACIONAL','DIPUTADO','DIPUTADA'}:return 'Representación legislativa'
    if org==J and (c.startswith('JUEZ') or c.startswith('MINISTRO')):return 'Magistratura judicial'
    if c.startswith(('FISCAL ','FISCALA ')) or c in {'FISCAL','FISCALA'}:return 'Función fiscal'
    if c.startswith(('EMBAJADOR','CONSUL','REPRESENTANTE PERMANENTE','ENCARGADO DE NEGOCIOS')):return 'Función diplomática'
    if (org==P and c=='PRESIDENTE DE LA REPUBLICA') or (org.startswith('MINISTERIO ') and c in {'MINISTRO','MINISTRA','SUBSECRETARIO','SUBSECRETARIA','SUB SECRETARIO'}):return 'Conducción del Ejecutivo'
    if c.startswith(('DIRECTOR','SUBDIRECTOR','SUB-DIRECTOR','SUB DIRECTOR','GERENTE','SUBGERENTE','SECRETARIO NACIONAL','SECRETARIA NACIONAL','PRESIDENTE','PRESIDENTA','VICEPRESIDENTE','VICEPRESIDENTA')):return 'Dirección y conducción institucional'
    return 'Otros cargos / revisión'

def run(raw):
    data=summarize(raw)
    counts=Counter();groups=Counter()
    rows=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''))
    for r in rows:
        org,c=norm(r['ORGANISMO']),norm(r['CARGO'])
        if org=='MINISTERIO DE TRABAJO Y SEGRIDAD SOCIAL (MTSS)':org=M
        counts[(org,c)]+=1
        groups[family(org,c)]+=1
    matches=[];seen=set()
    for org,label,aliases,amount,src in REFERENCES:
        assert Decimal(amount)>0
        keys={(org,c) for c in aliases}
        if seen & keys: raise ValueError('Alias duplicado')
        seen|=keys
        n=sum(counts[k] for k in keys)
        if n:
            matches.append({'organismo':org,'cargo':label,'filas_pep':n,'referencia_uyu':amount,'fuente':src,'alias':list(aliases),'tipo':'referencia_condicional' if src=='judicial' else 'referencia_del_cargo', 'referencia_min_uyu':JUDICIAL_MIN.get(label,amount), 'fuente_alternativa':'judicial_alt' if src=='judicial' else None})
    matched=sum(x['filas_pep'] for x in matches)
    honorary=sum(n for (o,c),n in counts.items() if o in JUNTAS and c in ('EDIL','EDILA'))
    assert honorary+matched<=data['filas']
    assert sum(groups.values())==data['filas']
    digest=hashlib.sha256(raw).hexdigest()
    return {'version':'3.1','fuente_pep':URL,'sha256':digest,'fecha_recurso':'2026-12-10' if digest=='7c7b48fa2a4afa6873ab6bd84fa59fa913c59ce94807775d100b22dcba0ad2f4' else None,'filas':data['filas'],'identificadores':data['identificadores'],'familias':groups.most_common(),'referencias':sorted(matches,key=lambda x:Decimal(x['referencia_uyu']),reverse=True),'filas_con_referencia':matched,'sin_referencia':data['filas']-matched,'honorarios':{'filas_pep':honorary,'fuente':HONORARIO,'regimen':'Cargo honorario; no implica ausencia de otros ingresos, compensaciones o reintegros.'},'pendientes':data['filas']-matched-honorary,'competencias':legal_groups(counts),'fuentes':SOURCES}

def render(data, dest):
    template=(ROOT/'panel-v3.html').read_text(encoding='utf8')
    encoded=json.dumps(data,ensure_ascii=False,indent=2).replace('<',r'\u003c')
    (dest/'exposicion.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    (dest/'index.html').write_text(template.replace('/*DATOS*/null',encoded),encoding='utf8')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('csv',type=Path);p.add_argument('--salida',type=Path,required=True);a=p.parse_args()
    result=run(a.csv.read_bytes());a.salida.mkdir(parents=True,exist_ok=False);render(result,a.salida)
    print(json.dumps({k:result[k] for k in ['filas','filas_con_referencia','sin_referencia','pendientes','honorarios','competencias','familias']},ensure_ascii=False,indent=2))
