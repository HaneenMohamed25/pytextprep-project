
import unittest
from pytextprep.steps.generate_ngrams import ngrams, char_ngrams


class TestNgrams(unittest.TestCase):
    def test_basic_ngrams(self):
        self.assertEqual(ngrams(["I", "love", "NLP"], 2),[("I", "love"), ("love", "NLP")])

    def test_n_greater_than_length(self):
        self.assertEqual(ngrams(["I", "love"], 3), [])

    def test_invalid_token_element(self):
        with self.assertRaises(ValueError):
            ngrams(["hello", 123], 2)

    def test_invalid_n_type(self):
        with self.assertRaises(TypeError):
            ngrams(["hello", "world"], "2")


class TestCharNgrams(unittest.TestCase):
    def test_basic_char_ngrams(self):
        self.assertEqual(
            char_ngrams("text", 3),["tex", "ext"])

    def test_n_greater_than_length(self):
        self.assertEqual(char_ngrams("hi", 3),[])

    def test_invalid_n_type(self):
        with self.assertRaises(TypeError):
            char_ngrams("hello", "2")

    def test_invalid_word_type(self):
        with self.assertRaises(TypeError):
            char_ngrams(123, 2)


if __name__ == "__main__":
    unittest.main()
