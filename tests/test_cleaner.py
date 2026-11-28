
import unittest
from pytextprep import TextCleaner


class TestTextCleaner(unittest.TestCase):

    def setUp(self):
        self.cleaner = TextCleaner()

    def test_lowercase(self):
        self.assertEqual(self.cleaner.lowercase("HELLO PYTHON"), "hello python")

    def test_remove_urls(self):
        self.assertEqual(self.cleaner.remove_urls("Visit https://google.com"), "Visit")

    def test_remove_punctuation(self):
        self.assertEqual(self.cleaner.remove_punctuation( "Hello, Python!" ), "Hello Python")

    def test_remove_stopwords(self):
        self.assertEqual(self.cleaner.remove_stopwords("This is a good movie"), "good movie")

    def test_normalize_arabic(self):
        self.assertEqual(self.cleaner.normalize_arabic("أَحْمَد"), "احمد")

    def test_unknown_step(self):
        with self.assertRaises(AttributeError):
            self.cleaner.unknown_step

    def test_step_with_parameters(self):
        self.assertEqual(self.cleaner.normalize_repeating_chars("soooo", keep=2), "soo")


if __name__ == "__main__":
    unittest.main()


