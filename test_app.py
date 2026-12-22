import unittest
import tempfile
from analizar import ROOT, build, compare, json, Path, simulate, summarize

def parse(text):
    return summarize(('CI,NOMBRE,CARGO,ORGANISMO\n'+text).encode('utf-8-sig'))

class TestPEP(unittest.TestCase):
    def test_schema(self):
        with self.assertRaises(ValueError): summarize(b'CI,OTRO\n')
    def test_empty(self):
        with self.assertRaises(ValueError): parse('')
    def test_width(self):
        with self.assertRaises(ValueError): parse('1,Ejemplo,Administracion')
    def test_normalization(self):
        d=parse('01,A,C, abc  d\n1,B,C,ABC D')
        self.assertEqual(d['organismos'],{'ABC D':2})
        self.assertEqual(d['identificadores'],2)
    def test_missing(self):
        d=parse(',A,,X')
        self.assertEqual((d['vacios']['CARGO'],d['identificadores'],d['filas']),(1,0,1))
    def test_roles(self):
        d=parse('1,A,J,X\n1,A,K,Y')
        self.assertEqual((d['repetidos'],d['duplicados'],d['filas']),(1,0,2))
    def test_duplicate(self):
        self.assertEqual(parse('1,A,J,X\n1,A,J,X')['duplicados'],1)
    def test_privacy(self):
        d=parse('12345678,PRIVADO,PERSONAL,ABC')
        for key in ('12345678','PRIVADO','PERSONAL'): self.assertNotIn(key,json.dumps(d))
    def test_comparison(self):
        d=compare(parse('1,A,J,X\n2,B,K,X'),parse('3,C,J,Y'))
        self.assertEqual(d,{'X':-2,'Y':1})
    def test_synthetic(self):
        a=simulate()
        self.assertEqual(a,simulate())
        self.assertTrue(all(x['aciertos']+x['omitidas']==20 for x in a))
        self.assertGreater(a[0]['falsas'],a[-1]['falsas'])
    def test_snapshot(self):
        d=json.loads((ROOT/'muestra.json').read_text(encoding='utf8'))
        self.assertEqual((d['filas'],d['identificadores'],len(d['organismos'])),(5595,5594,124))
        self.assertEqual(sum(d['organismos'].values()),d['filas'])
        self.assertEqual(sum(sorted(d['organismos'].values(),reverse=True)[:3]),1452)
    def test_offline(self):
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder)/'panel'
            build({'x':'</script><script>'},out)
            page=(out/'index.html').read_text(encoding='utf8')
            self.assertNotIn('/*DATOS*/null',page)
            self.assertNotIn('</script><script>',page)
            with self.assertRaises(FileExistsError): build({},out)
