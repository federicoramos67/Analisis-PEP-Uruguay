"""Reproducible aggregate analysis and fictional transaction evaluation."""
from pathlib import Path
import json, subprocess, hashlib, random, math, time, argparse, sys
from collections import Counter
from datetime import datetime, date
import duckdb
from analizar import summarize, fetch, URL, ROOT

def verify(d):
    if not isinstance(d['organismos'],dict) or not d['organismos']:
        raise ValueError('Sin organismos')
    if any(type(n)!=int or n<=0 for n in d['organismos'].values()):
        raise ValueError('Conteos inválidos')
    if sum(d['organismos'].values())!=d['filas']:
        raise ValueError('Total inconsistente')
    return d

def category(k):
    if k.startswith('JUNTA DEPARTAMENTAL'): return 'Juntas departamentales'
    if k.startswith('INTENDENCIA DE'): return 'Intendencias'
    if k.startswith('MINISTERIO DE'): return 'Ministerios'
    if k in ('PODER JUDICIAL','PODER LEGISLATIVO','PODER EJECUTIVO'): return 'Poderes del Estado'
    if k.startswith('FISCALIA GENERAL'): return 'Fiscalía'
    if k.startswith('BANCO '): return 'Etiquetas con prefijo BANCO'
    return 'Otras etiquetas (sin clasificar)'

def normalized(k):
    return k.replace('MINISTERIO DE TRABAJO Y SEGRIDAD SOCIAL (MTSS)','MINISTERIO DE TRABAJO Y SEGURIDAD SOCIAL (MTSS)')

def sql(current, historic, db):
    verify(current);verify(historic)
    with duckdb.connect(str(db)) as c:
        c.execute('create table registros(corte varchar, etiqueta varchar, entidad varchar, grupo varchar, filas integer)')
        for label,d in [('Histórico',historic),('Actual',current)]:
            c.executemany('insert into registros values (?,?,?,?,?)',[(label,k,normalized(k),category(normalized(k)),v) for k,v in d['organismos'].items()])
        groups=c.execute("select grupo,sum(filas) n from registros where corte='Actual' group by grupo order by n desc, grupo").fetchall()
        changes=c.execute("""select entidad,sum(case when corte='Histórico' then filas else 0 end) anterior,
        sum(case when corte='Actual' then filas else 0 end) actual, actual-anterior variacion
        from registros group by entidad order by abs(variacion) desc, entidad""").fetchall()
        assert sum(n for _,n in groups)==current['filas']
        assert sum(r[3] for r in changes)==current['filas']-historic['filas']
    return groups,changes

def synthetic(seed,n):
    rng=random.Random(seed)
    rows=[]
    for i in range(n):
        # Labels and distributions deliberately overlap. No real persons.
        y=rng.random()<.08
        ratio=rng.lognormvariate(.95 if y else .2,.8)
        frequency=max(1,int(rng.lognormvariate(1.4 if y else .9,.75)))
        score=math.log1p(ratio)+.35*math.log1p(frequency)
        rows.append((y,score))
    return rows

def metrics(rows,t):
    tp=sum(y and s>=t for y,s in rows)
    fp=sum(not y and s>=t for y,s in rows)
    fn=sum(y and s<t for y,s in rows)
    tn=len(rows)-tp-fp-fn
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=tp/(tp+fp) if tp+fp else 0,
                recall=tp/(tp+fn) if tp+fn else 0,
                f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0)
def experiment():
    cal=synthetic(412,2000);ev=synthetic(413,4000)
    thresholds=[i/20 for i in range(15,61)]
    t=max(thresholds,key=lambda x:metrics(cal,x)['f1'])
    return dict(calibracion=len(cal),evaluacion=len(ev),umbral=t,calibracion_metricas=metrics(cal,t),
                evaluacion_metricas=metrics(ev,t),curva=[dict(umbral=x,**metrics(ev,x)) for x in thresholds])

def main():
    p=argparse.ArgumentParser();p.add_argument('--actualizar',action='store_true');p.add_argument('--datos',type=Path);p.add_argument('--salida',type=Path,required=True);a=p.parse_args()
    start=time.perf_counter()
    if a.actualizar and a.datos: p.error('Usar una sola fuente')
    current=fetch() if a.actualizar else json.loads((a.datos or ROOT/'muestra.json').read_text(encoding='utf8'))
    from analizar import public_aggregate
    public_aggregate(current)
    old=json.loads((ROOT/'historico.json').read_text(encoding='utf8'))
    a.salida.mkdir(parents=True,exist_ok=False)
    groups,changes=sql(current,old,a.salida/'pep.duckdb')
    result=dict(actual=current['filas'],historico=old['filas'],fecha_recurso=current['fecha'],fecha_historico=old['fecha_archivo_git'],
                sha256=current['sha256'],grupos=groups,cambios=changes,simulacion=experiment())
    (a.salida/'analisis.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    print('SQL y evaluación',round(time.perf_counter()-start,3),'s',result['simulacion']['evaluacion_metricas'])
if __name__=='__main__':main()
