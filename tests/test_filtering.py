
import unittest
from pytextprep.steps.filtering import remove_stopwords,expand_contractions


class TestRemoveStopwords(unittest.TestCase):
    def test_stopwords(self):
        self.assertEqual(remove_stopwords("This is not a good movie"),"not good movie")
    def test_remove_stopwords_case_insensitive(self):
        self.assertEqual(remove_stopwords("THE end"),"end")
    def test_custom_words(self):
        self.assertEqual(remove_stopwords("Hello Python World",custom_words=["Hello"]),"Python World" )
    def test_empty_string(self):
      self.assertEqual(remove_stopwords(""), "")
 
    def test_invalid_input(self):
        with self.assertRaises(TypeError):
           remove_stopwords(2003)

    def test_filtering_functions_with_empty_string(self):
       self.assertEqual(remove_stopwords(""), "")
   

class TestExpandContractions(unittest.TestCase):
    def test_contractions(self):
        self.assertEqual(expand_contractions("Don't worry, We're here"),"Do not worry, We are here")
    def test_expand_contractions_curly_apostrophe(self):
       self.assertEqual(expand_contractions("They’re here"),"They are here")
    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            expand_contractions(2003)

    def test_contractions_with_empty_string(self):
      self.assertEqual(expand_contractions(""), "")

if __name__ == "__main__":
    unittest.main()

