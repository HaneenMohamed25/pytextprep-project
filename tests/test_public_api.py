
import unittest
import pytextprep

from pytextprep import (
    Pipeline,
    lowercase,
    remove_urls,
    remove_stopwords,
    word_tokenize,
    normalize_slang,
    ngrams,
    remove_accents,
    lemmatize,
)


class TestPublicAPI(unittest.TestCase):

    def test_package_version(self):
        self.assertEqual(pytextprep.__version__, "0.1.0")

    def test_public_imports(self):
        self.assertTrue(callable(lowercase))
        self.assertTrue(callable(remove_urls))
        self.assertTrue(callable(remove_stopwords))
        self.assertTrue(callable(word_tokenize))
        self.assertTrue(callable(normalize_slang))
        self.assertTrue(callable(ngrams))
        self.assertTrue(callable(remove_accents))
        self.assertTrue(callable(lemmatize))

    def test_pipeline_import(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertEqual(pipeline.transform("HELLO"),"hello")

    def test_steps_are_registered(self):
        from pytextprep.registry import available_steps

        steps = available_steps()

        self.assertIn("lowercase", steps)
        self.assertIn("remove_urls", steps)
        self.assertIn("remove_stopwords", steps)
        self.assertIn("normalize_slang", steps)


if __name__ == "__main__":
    unittest.main()
