from pathlib import Path
import argparse,sys,subprocess,zipfile,time,hashlib,json,tempfile,platform
from datetime import datetime
from analizar import ROOT, URL, build, fetch, simulate

FILES=['analizar.py','test_app.py','README.md','README.en.md','panel.html','pyproject.toml','muestra.json','ejecutar.py','LICENSE']

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--actualizar',action='store_true')
    parser.add_argument('--avanzado',action='store_true')
    args=parser.parse_args()
    start=time.perf_counter()
    marks={}
    def tick(k):
        nonlocal last
        now=time.perf_counter()
        marks[k]=round(now-last,4)
        last=now
    last=start
    def test(folder):
        subprocess.run([sys.executable,'-I','-B','-m','unittest','discover','-s',str(folder),'-p','test_app.py'],cwd=folder,check=True)
    test(ROOT)
    tick('pruebas')
    data=fetch() if args.actualizar else json.loads((ROOT/'muestra.json').read_text(encoding='utf8'))
    if sum(data['organismos'].values())!=data['filas'] or data['fuente']!=URL:
        raise ValueError('Fuente o suma incorrecta')
    tick('datos')
    data['simulacion']=simulate()
    dest=ROOT/'resultados'/datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    build(data,dest)
    tick('tablero')
    package=dest/'PEP-Uruguay.zip'
    with zipfile.ZipFile(package,'x',zipfile.ZIP_DEFLATED) as z:
        for name in FILES: z.write(ROOT/name,name)
        for name in ['index.html','indicadores.json']: z.write(dest/name,name)
    with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(package) as z:
        if z.testzip(): raise ValueError('ZIP dañado')
        z.extractall(tmp)
        test(Path(tmp))
        subprocess.run([sys.executable,'-B','-c', 'from analizar import build; import json; from pathlib import Path; build(json.loads(Path("indicadores.json").read_text(encoding="utf8")),Path("repeticion"))'],cwd=tmp,check=True)
        for name in ['index.html','indicadores.json']:
            if (Path(tmp)/name).read_bytes() != (Path(tmp)/'repeticion'/name).read_bytes():
                raise ValueError('Reproducción no idéntica: '+name)
    tick('paquete_y_repeticion')
    if args.avanzado:
        subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(ROOT)],cwd=ROOT,check=True)
        extra=dest/'avanzado'
        subprocess.run([sys.executable,str(ROOT/'avanzado.py'),'--datos',str(dest/'indicadores.json'),'--salida',str(extra)],check=True)
        subprocess.run([sys.executable,str(ROOT/'publicar.py'),str(extra)],check=True)
        tick('sql_e_informe')
    report=dict(python=platform.python_version(),segundos=marks,total_s=round(time.perf_counter()-start,4),
                filas=data['filas'],origen='descarga' if args.actualizar else 'agregado local',
                sha256_zip=hashlib.sha256(package.read_bytes()).hexdigest(),bytes_zip=package.stat().st_size)
    (dest/'metricas.json').write_text(json.dumps(report,indent=2),encoding='utf8')
    print(dest)
    print(report)

if __name__=='__main__': main()

