from pathlib import Path
import json,sys,subprocess
from PIL import Image, ImageDraw, ImageFont
out=Path(sys.argv[1]); d=json.loads((out/'analisis.json').read_text(encoding='utf8')); m=d['simulacion']['evaluacion_metricas']
base=Path('C:/Windows/Fonts')
def font(n,b=False):return ImageFont.truetype(str(base/('arialbd.ttf' if b else 'arial.ttf')),n)
def slide(i,title,number,subtitle,lines):
    im=Image.new('RGB',(1080,1080),'#101917'); dr=ImageDraw.Draw(im)
    def t(x,y,s,size,color='#e5ebdf',bold=False): dr.text((x,y),s,font=font(size,bold),fill=color)
    t(76,65,'FEDE FACTORY   /   PEP URUGUAY',26,'#b5e37c',True)
    t(76,155,title,55,bold=True); t(76,280,number,120,'#b5e37c',True);t(76,440,subtitle,36)
    y=560
    for line in lines:t(76,y,line,34,'#a8bcb0');y+=55
    dr.line((76,930,1004,930),fill='#354b42',width=2)
    t(76,964,'DATOS ABIERTOS  ·  PYTHON  ·  DUCKDB',24,'#b5e37c')
    t(940,964,f'0{i}',28,'#b5e37c',True)
    im.save(out/f'video-{i}.png')
slide(1,'Exposición política',f"{d['actual']:,}",'registros del listado nacional',['Fuente: SENACLAFT','Distribución por instituciones','PEP no implica actividad ilícita'])
slide(2,'Datos comparados',f"{d['historico']:,} / {d['actual']:,}",'dos archivos agregados',['Archivo Git anterior: sin fecha de corte','No demuestra una tendencia temporal','Sin seguimiento individual'])
slide(3,'Alertas simuladas',f"{m['precision']:.1%}",'precisión en 4.000 operaciones ficticias',[f"{m['fp']} falsas alertas · {m['fn']} omisiones",'Datos ficticios y evaluación independiente','No es un detector de lavado de activos'])
listfile=out/'video-list.txt'
listfile.write_text(''.join(f"file 'video-{i}.png'\nduration 7\n" for i in range(1,4))+"file 'video-3.png'\n",encoding='ascii')
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listfile),'-r','25','-t','21','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'demo.mp4')],check=True)
