import csv,io,json,tempfile,unittest
from pathlib import Path
from exposicion import run,render,family,P,M,J,L
def make(rows):
    s=io.StringIO(newline='');w=csv.writer(s);w.writerow(['CI','NOMBRE','CARGO','ORGANISMO']);w.writerows(rows);return s.getvalue().encode()
class TestExposicion(unittest.TestCase):
    def test_cruce_org(self):
        d=run(make([['12345678','PRIVADO','MINISTRO',M],['2','A','MINISTRO','OTRO'],['3','B','DIRECTOR NACIONAL',M]]))
        self.assertEqual(d['filas_con_referencia'],1);self.assertEqual(d['sin_referencia'],2)
        self.assertNotIn('12345678',json.dumps(d));self.assertNotIn('PRIVADO',json.dumps(d))
    def test_no_inferencia(self):
        d=run(make([['1','A','DIRECTOR NACIONAL',M],['2','B','<PERSONA>',P]]))
        self.assertEqual(d['filas_con_referencia'],0);self.assertNotIn('<PERSONA>',json.dumps(d))
    def test_intervalo(self):
        d=run(make([['1','A','JUEZ LETRADO',J]]))
        x=d['referencias'][0];self.assertEqual(x['referencia_min_uyu'],'261764');self.assertEqual(x['referencia_uyu'],'329109');self.assertEqual(x['tipo'],'referencia_condicional')
    def test_aliases(self):
        d=run(make([['1','A','MINISTRO','MINISTERIO DE TRABAJO Y SEGRIDAD SOCIAL (MTSS)'],['2','B','SECRETARIA NACIONAL ANTILAVADO',P]]))
        self.assertEqual(d['filas_con_referencia'],2)
    def test_familias(self):
        self.assertEqual(family(L,'SENADORA'),'Representación legislativa')
        self.assertEqual(family(J,'MINISTRO SUPREMA CORTE DE JUSTICIA'),'Magistratura judicial')
        self.assertEqual(family(M,'MINISTRO'),'Conducción del Ejecutivo')
    def test_html(self):
        d=run(make([['1','A','PRESIDENTE DE LA REPUBLICA',P]]))
        with tempfile.TemporaryDirectory() as tmp:
            render(d,Path(tmp));page=(Path(tmp)/'index.html').read_text(encoding='utf8')
            self.assertIn('1117165.67',page);self.assertNotIn('/*DATOS*/null',page)
    def test_snapshot(self):
        d=json.loads((Path(__file__).parent/'exposicion.json').read_text(encoding='utf8'))
        self.assertEqual(sum(n for _,n in d['familias']),5595)
        self.assertEqual(sum(x['filas_pep'] for x in d['referencias']),596)
        self.assertEqual(d['sin_referencia'],4999)
