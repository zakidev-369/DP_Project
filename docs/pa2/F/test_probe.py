import tempfile, unittest
from probe import *
class Alignment(unittest.TestCase):
    def test_all_layouts(self):
        with tempfile.TemporaryDirectory() as root:
            for g in range(5):
                for c in range(4):
                    with self.subTest(g=g,c=c):
                        self.assertTrue(fixture(g,c,LocalStore(root))['aligned'])
    def test_displaced(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertFalse(fixture(0,0,LocalStore(root),100)['aligned'])
    def test_bounds(self):
        with self.assertRaises(ValueError):
            EvidenceLinker.crop(fitz.Pixmap(fitz.csRGB,fitz.IRect(0,0,50,50),0),[-1,1,30,20])
    def test_gate_boundary(self):
        for n in (17,18,20):
            self.assertEqual(gate([dict(page=i,aligned=i<n) for i in range(20)]),n>=18)
    def test_duplicates(self):
        self.assertFalse(gate([dict(page='same',aligned=True)]*20))
    def test_image_required(self):
        self.assertLess(FusedDetector.score('Continue','button',bytes(100)),3)
    def test_text_required(self):
        self.assertLess(FusedDetector.score('Options','button',bytes(range(255))),3)
    def test_structure_required(self):
        self.assertLess(FusedDetector.score('Continue','script',bytes(range(255))),3)
    def test_manifest(self):
        from field import validate
        rows=[dict(url=f'https://s{i%5}.example/{i}',group=str(i%5),permission_ref='test',selector='button',expected_text='Continue',outside_dataset=True) for i in range(20)]
        validate(rows)
        rows[-1]['outside_dataset']=False
        with self.assertRaises(ValueError): validate(rows)
    def test_no_consent(self):
        from field import validate
        with self.assertRaises(ValueError):
            validate([dict(url=f'https://s{i%5}.example/{i}',group=str(i%5),permission_ref='',selector='button',expected_text='Continue',outside_dataset=True) for i in range(20)])
