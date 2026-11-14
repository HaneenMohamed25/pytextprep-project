import unittest
from pytextprep.steps.lemmatizer import lemmatize


class TextLemmatize(unittest.TestCase):
    def test_irregular(self):
        self.assertEqual(lemmatize("children mice went gone was" ),"child mouse go go be")

    def test_regular_plural_ies(self):
        self.assertEqual(lemmatize("studies parties cities"),"study party city")
    def test_regular_plural_es(self):
        self.assertEqual(lemmatize("classes boxes watches dishes"),"class box watch dish")
    def test_regular_plural_s(self):
        self.assertEqual(lemmatize("emails books cars"),"email book car")
    def test_words_ending_with_ss_us_is(self):
        self.assertEqual(lemmatize("class bus analysis"),"class bus analysis" )
    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            lemmatize(2003)
 
if __name__=="__main__":
    unittest.main()

