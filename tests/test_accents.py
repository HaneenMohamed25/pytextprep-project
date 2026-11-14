import unittest
from pytextprep.steps.accents import remove_accents


class TestRemoveAccents(unittest.TestCase):
    def test_remove_accent(self):
        self.assertEqual(remove_accents("ÉCOLE café Python brûlée" ), "ECOLE cafe Python brulee")

  
    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            remove_accents(2003)
    def test_accent_with_empty_string(self):
       self.assertEqual( remove_accents(""), "")
 
if __name__=="__main__":
    unittest.main()

 