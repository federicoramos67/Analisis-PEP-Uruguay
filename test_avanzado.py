import unittest, tempfile, json
from pathlib import Path
from analizar import ROOT, public_aggregate
from avanzado import experiment, sql, verify, normalized, category

class TestAdvanced(unittest.TestCase):
    def test_totals(self):
        a,b=[json.loads((ROOT/f).read_text(encoding='utf8')) for f in ('muestra.json','historico.json')]
        with tempfile.TemporaryDirectory() as tmp:
            groups,changes=sql(a,b,Path(tmp)/'test.duckdb')
        self.assertEqual(sum(n for _,n in groups),5595)
        self.assertEqual(sum(x[3] for x in changes),4738)
        self.assertEqual(dict(groups)['Juntas departamentales'],1246)
    def test_experiment(self):
        a=experiment(); self.assertEqual(a,experiment())
        m=a['evaluacion_metricas']
        self.assertEqual(sum(m[k] for k in ('tp','fp','tn','fn')),4000)
        self.assertGreater(m['fp'],0)
        self.assertGreater(m['fn'],0)
        self.assertEqual(m['precision'],m['tp']/(m['tp']+m['fp']))
        self.assertEqual(max(x['f1'] for x in a['curva']) >= 0,True)
    def test_validation(self):
        for d in ({'organismos':{'X':True},'filas':1},{'organismos':{'X':2},'filas':1}):
            with self.assertRaises(ValueError): verify(d)
    def test_privacy(self):
        with self.assertRaises(ValueError): public_aggregate({'organismos':{'PERSONA NUEVA':1}})
    def test_category(self):
        self.assertEqual(category('BANCO PRIVADO FICTICIO'),'Etiquetas con prefijo BANCO')
        self.assertEqual(normalized('MINISTERIO DE TRABAJO Y SEGRIDAD SOCIAL (MTSS)'),'MINISTERIO DE TRABAJO Y SEGURIDAD SOCIAL (MTSS)')
