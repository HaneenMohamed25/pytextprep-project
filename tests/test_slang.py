import unittest
from pytextprep.steps.slang import normalize_slang


class TestNormalizeSlang(unittest.TestCase):
    def test_slang(self):
        self.assertEqual(normalize_slang("BRB omg idk!"),"be right back oh my god i do not know!")
    def test_custom_table(self):
        self.assertEqual(normalize_slang("hi MM",table={"MM":"Mom"}),"hi Mom")

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
           normalize_slang(2003)
    def test_slang_with_empty_string(self):
        self.assertEqual(normalize_slang(""), "")
   

if __name__ == "__main__":
    unittest.main()

