import unittest
from pytextprep import Pipeline
from pytextprep.exceptions import UnknownStepError,InvalidStepParamsError


class TestPipeline(unittest.TestCase):

    def test_create_pipeline(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertIsInstance(pipeline, Pipeline)

    def test_empty_pipeline(self):
        pipeline = Pipeline([])
        self.assertEqual(pipeline.transform("  Hi  "), "  Hi  ")


    def test_transform_multiple_steps(self):
        pipeline = Pipeline([
            ("lowercase", {}),
            ("normalize_whitespace", {}),
        ])
        self.assertEqual(pipeline.transform("  HELLO    PYTHON  "),"hello python")

    def test_transform_with_parameters(self):
        pipeline = Pipeline([
            ("remove_punctuation", {"keep_emojis": False}),
        ])
        self.assertEqual(pipeline.transform("Hello! 😊"), "Hello")

    def test_transform_invalid_input(self):
        pipeline = Pipeline([("lowercase", {})])
        with self.assertRaises(TypeError):
            pipeline.transform(2003)

    def test_transform_batch(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertEqual(pipeline.transform_batch(["HELLO", "GOODBYE"]),["hello", "goodbye"])

    def test_transform_batch_in_order(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertEqual(pipeline.transform_batch(["A", "", "B"]),["a", "", "b"])

    def test_transform_batch_empty_list(self):
        pipeline = Pipeline([("lowercase", {})])
        self.assertEqual(pipeline.transform_batch([]), [])

    def test_transform_batch_rejects_string(self):
        pipeline = Pipeline([("lowercase", {})])
        with self.assertRaisesRegex(TypeError, "expected list, got str"):
            pipeline.transform_batch("HELLO")

    def test_transform_batch_rejects_non_string_item(self):
        pipeline = Pipeline([("lowercase", {})])
        with self.assertRaisesRegex(TypeError, "expected str, got int"):
            pipeline.transform_batch(["HELLO", 123])

    def test_pipeline_repr(self):
        steps = [
            ("lowercase", {}),
            ("normalize_whitespace", {}),
        ]
        pipeline = Pipeline(steps)
        self.assertEqual(repr(pipeline), f"Pipeline(steps={steps!r})")

    def test_unknown_step(self):
        with self.assertRaises(UnknownStepError):
            Pipeline([("unknown_step_xyz", {})])

    def test_unknown_step_suggestion(self):
        with self.assertRaisesRegex(UnknownStepError, "Did you mean 'remove_urls'"):
            Pipeline([("remove_url", {})])

    def test_invalid_params_type(self):
        with self.assertRaises(InvalidStepParamsError):
            Pipeline([("lowercase", [])])

    def test_unexpected_parameter(self):
        with self.assertRaises(InvalidStepParamsError):
            Pipeline([("lowercase", {"unknown_param": True})])

    def test_transform_same_text_twice_has_same_result(self):
        pipeline = Pipeline([
            ("lowercase", {}),
            ("normalize_whitespace", {}),
        ])
        text = "  HELLO    PYTHON  "

        first_result = pipeline.transform(text)
        second_result = pipeline.transform(text)
        self.assertEqual(first_result, second_result)
        self.assertEqual(first_result, "hello python")


if __name__ == "__main__":
    unittest.main()

