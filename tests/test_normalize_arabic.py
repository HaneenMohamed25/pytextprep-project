import unittest
from pytextprep.steps.normalize_arabic import normalize_arabic

class TestNormalizeArabic(unittest.TestCase):
    def test_remove_tashkeel(self):
        self.assertEqual(normalize_arabic("مُحَمَّدٌ هبة"),"محمد هبة")

    def test_remove_tatweel(self):
        self.assertEqual(
            normalize_arabic("كبيـــر"), "كبير")

    def test_remove_alef(self):
        self.assertEqual(
            normalize_arabic("أحمد إسلام آدم"), "احمد اسلام ادم")

    def test_normalize_alef_maqsura(self):
        self.assertEqual(normalize_arabic("هدى مصطفى"),"هدي مصطفي")


    def test_taa_marbuta(self):
        self.assertEqual( normalize_arabic("مُحَمَّدٌ يذهب إلى المدرسة",taa_marbuta=True),"محمد يذهب الي المدرسه")

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            normalize_arabic(2003)

    def test_arabic_with_empty_string(self):
        self.assertEqual(normalize_arabic(""), "")
       
    
if __name__ == "__main__":
    unittest.main()
