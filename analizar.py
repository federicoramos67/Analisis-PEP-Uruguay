"""Análisis agregado de la lista PEP de SENACLAFT. Python 3.12+."""
import argparse
import csv
import hashlib
import io
import json
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = ("https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/"
       "resource/fdb17214-13a8-4604-acec-b11a1c612957/download/lista-actualizada-de-pep.csv")
FIELDS = ["CI", "NOMBRE", "CARGO", "ORGANISMO"]


def normalize(value):
    return " ".join(value.upper().split())


def summarize(raw):
    rows = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    if next(rows, None) != FIELDS:
        raise ValueError("Cambió el esquema de la fuente")
    groups, ids, missing = Counter(), Counter(), Counter()
    seen = set()
    for n, row in enumerate(rows, 2):
        if len(row) != 4:
            raise ValueError(f"Ancho incorrecto en registro {n}")
        item = tuple(map(normalize, row))
        seen.add(item)
        for key, value in zip(FIELDS, item):
            missing[key] += int(not value)
        if item[0]:
            ids[item[0]] += 1
        groups[item[3] or "SIN ORGANISMO"] += 1
    total = groups.total()
    if not total:
        raise ValueError("Sin datos")
    return dict(filas=total, identificadores=len(ids), repetidos=sum(v>1 for v in ids.values()),
                duplicados=total-len(seen), vacios=dict(missing),
                organismos=dict(sorted(groups.items(), key=lambda kv: (-kv[1],kv[0]))))


def public_aggregate(data):
    """Fail closed: never export unreviewed institution strings from new files."""
    approved = json.loads((ROOT/'muestra.json').read_text(encoding='utf8'))['organismos']
    if set(data['organismos']) - set(approved):
        raise ValueError('Etiquetas nuevas: revisión local requerida antes de exportar')
    return data


def fetch():
    with urllib.request.urlopen(URL, timeout=45) as response:
        raw = response.read(15_000_001)
        if len(raw)>15_000_000:
            raise ValueError("Descarga demasiado grande")
        stamp = parsedate_to_datetime(response.headers["Last-Modified"]).date().isoformat()
    return dict(**public_aggregate(summarize(raw)), fuente=URL, fecha=stamp,
                sha256=hashlib.sha256(raw).hexdigest())


def compare(a,b):
    """Cambios de conteo por etiqueta, sin vincular personas."""
    x,y = a["organismos"], b["organismos"]
    return {k:y.get(k,0)-x.get(k,0) for k in sorted(set(x)|set(y))}


def simulate():
    """Escenario artificial sin vínculo con personas, organismos ni IDs reales."""
    import random
    rng=random.Random(412)
    examples=[]
    for i in range(300):
        normal=rng.randint(100,900)
        event=i%15==0
        observed=normal*rng.choice([2,4,6]) if event else normal*rng.choice([1,1,1,2,3,4])
        examples.append((event,observed/normal))
    results=[]
    for threshold in (3,4,5):
        tp=sum(event and ratio>=threshold for event,ratio in examples)
        fp=sum(not event and ratio>=threshold for event,ratio in examples)
        results.append(dict(umbral=threshold,aciertos=tp,falsas=fp,omitidas=20-tp))
    return results


def build(data, dest):
    dest.mkdir(parents=True,exist_ok=False)
    info=json.dumps(data,ensure_ascii=False,indent=2)
    (dest/"indicadores.json").write_text(info,encoding="utf8")
    page=(ROOT/"panel.html").read_text(encoding="utf8")
    (dest/"index.html").write_text(page.replace("/*DATOS*/null",info.replace("<",r"\u003c")),encoding="utf8")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--actualizar",action="store_true")
    p.add_argument("--anterior",type=Path,help="indicadores.json de un corte anterior")
    args=p.parse_args()
    start=time.perf_counter()
    data=fetch() if args.actualizar else json.loads((ROOT/"muestra.json").read_text(encoding="utf8"))
    data["simulacion"]=simulate()
    if args.anterior:
        prev=json.loads(args.anterior.read_text(encoding="utf8"))
        if prev["fuente"]!=URL or prev["fecha"]>=data["fecha"]:
            p.error("Se requiere un corte anterior del mismo recurso")
        data["cambio"]=compare(prev,data)
        data["desde"]=prev["fecha"]
    out=ROOT/"resultados"/datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    build(data,out)
    print(out/"index.html")
    print(data["filas"],"filas",len(data["organismos"]),"etiquetas",round(time.perf_counter()-start,3),"s")
