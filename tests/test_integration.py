import unittest
from pytextprep import (
    Pipeline,
    remove_urls,
    remove_punctuation,
    normalize_repeating_chars,
    lowercase,
)
from pytextprep.exceptions import UnknownStepError,InvalidStepParamsError


class TestIntegration(unittest.TestCase):

    def test_example1_functional_api(self):
        raw_input = "   Check out https://example.com!! I looove NLP #2026 😊...   "

        step1 = remove_urls(raw_input)
        step2 = remove_punctuation(step1)
        step3 = normalize_repeating_chars(step2)

        self.assertEqual(step3,"Check out I love NLP 2026 😊")

  
    def test_example2_pipeline(self):
        nlp_pipeline = Pipeline([
            ("remove_urls", {}),
            ("expand_contractions", {}),
            ("remove_punctuation", {"keep_emojis": False}),
            ("remove_stopwords", {"custom_words": ["check"]}),
            ("lowercase", {}),
            ("lemmatize", {}),
        ])

        raw_text = "I don't like spam emails! Visit https://test.com right NOW."
        processed_text = nlp_pipeline.transform(raw_text)

        self.assertEqual(processed_text,"not like spam email visit right")


    def test_example3_arabic(self):
        arabic = Pipeline([
            ("normalize_arabic", {}),
            ("remove_punctuation", {}),
        ])

        result = arabic.transform("أَهْلاً بِكُم في الـــمـعهد!!")

        self.assertEqual(result,"اهلا بكم في المعهد")


    def test_unknown_step_error(self):
        with self.assertRaisesRegex(UnknownStepError,"Did you mean 'remove_urls'"):
            Pipeline([("remove_url", {})])

    def test_invalid_parameter_error(self):
        with self.assertRaisesRegex(InvalidStepParamsError,"unexpected parameter 'keep_emoji'"):
            Pipeline([("remove_punctuation", {"keep_emoji": False})])

    def test_invalid_input_type(self):
        with self.assertRaisesRegex(TypeError,"expected str, got int"):
            lowercase(2003)


if __name__ == "__main__":
    unittest.main()
