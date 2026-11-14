import unittest
from pytextprep.steps.tokenize import word_tokenize, sent_tokenize

class TestWordTokenize(unittest.TestCase):

    def test_word_tokenize(self):
        self.assertEqual(word_tokenize("Hello, Python! How are you? isn't right "),["Hello", "Python", "How", "are", "you","isn't","right"])

 
    def test_keep_hyphens(self):
        self.assertEqual(word_tokenize(" love State-of-the-art and  machine-learning"),["love","State-of-the-art","and", "machine-learning"])

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            word_tokenize(2003)

    def test_tokenizers_with_empty_string(self):
        self.assertEqual(word_tokenize(""), [])
 

class TestSentTokenize(unittest.TestCase):
        def test_basic_sentence(self):
         self.assertEqual(sent_tokenize("Hello! How are you?"), ["Hello!", "How are you?"])

        def test_abbreviations(self):
            self.assertEqual(sent_tokenize("Dr. Ali is here. Mr. Ahmed is there."),["Dr. Ali is here.", "Mr. Ahmed is there."] )

        def test_decimal_numbers(self):
            self.assertEqual(sent_tokenize("The price is 3.5 EGP. It is cheap!"),["The price is 3.5 EGP.", "It is cheap!"])

        def test_sent_tokenize_decimal_and_abbreviation(self):
          self.assertEqual(sent_tokenize("Pi is 3.14. Use e.g. this one!"), ["Pi is 3.14.", "Use e.g. this one!"] )

        def test_invalid_input(self):
          with self.assertRaises(TypeError):
             sent_tokenize(123)

        def test_tokenizers_with_empty_string(self):
             self.assertEqual(sent_tokenize(""), [])


if __name__=="__main__":
    unittest.main()
