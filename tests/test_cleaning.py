import unittest

from pytextprep.steps.cleaning import (
    lowercase,
    normalize_whitespace,
    remove_urls,
    remove_emails,
    remove_punctuation,
    normalize_repeating_chars,
    remove_mentions,
    remove_digits,
    remove_hashtags,
    remove_html,
    handle_emojis,
    is_emoji,
)

class TestCleaning(unittest.TestCase):

    def test_lowercase(self):
        self.assertEqual(lowercase(" HI NLP Rocks"), " hi nlp rocks")



    def test_normalize_whitespace(self):
        self.assertEqual(normalize_whitespace("  Hello    Python  "),"Hello Python")

 
    def test_remove_urls(self):
        self.assertEqual(remove_urls("Visit https://google.com now"),"Visit now")
    def test_remove_url_with_final_period(self):
        self.assertEqual(remove_urls("go to https://a.io/x?y=1."),"go to .")
    def test_remove_invalid_url(self):
       text = "not a url: http:/broken"
       self.assertEqual(remove_urls(text), text)
    def test_remove_urls_with_replacement(self):
        self.assertEqual(remove_urls("Visit https://google.com now", replace_with="LINK"),"Visit LINK now")



    def test_remove_emails(self):
        self.assertEqual(remove_emails("Contact test@gmail.com please"),"Contact please")
    def test_remove_email_with_multiple_domain_parts(self):
        self.assertEqual(remove_emails("write to ali@iti.gov.eg today"),"write to today")
    def test_remove_emails_custom_replacement(self):
        self.assertEqual(remove_emails("Contact test@gmail.com", replace_with="EMAIL"),"Contact EMAIL")


    def test_remove_punctuation(self):
        self.assertEqual(remove_punctuation("stop-words?, don't!!"),"stop words dont")
    def test_remove_punctuation_keep_emojis(self):
        self.assertEqual(remove_punctuation("Hello! 😊", keep_emojis=True),"Hello 😊")
    def test_remove_punctuation_remove_emojis(self):
        self.assertEqual(remove_punctuation("Hello! 🔥", keep_emojis=False),"Hello" )



    def test_normalize_repeating_chars(self):
        self.assertEqual(normalize_repeating_chars("I looove it, sooo good"),"I love it, so good")

    
    def test_remove_mentions(self):
        self.assertEqual(remove_mentions("Hello @john @maria how are you"),"Hello how are you")


    def test_remove_digits(self):
        self.assertEqual(remove_digits("Python 3 is great in 2026"),"Python is great in")


    def test_remove_hashtags(self):
        self.assertEqual( remove_hashtags("I love #Python and #Coding"), "I love and")
    def test_remove_hashtags_keep_word(self):
        self.assertEqual(remove_hashtags("I love #Python", keep_word=True),"I love Python")



    def test_remove_html(self):
        self.assertEqual(remove_html("<h1>Hello</h1><p>World</p>"),"HelloWorld")


    def test_is_emoji_true(self):
        self.assertTrue(is_emoji("🔥"))
    def test_is_emoji_false(self):
        self.assertFalse(is_emoji("A"))

  
    def test_handle_emojis_remove(self):
        self.assertEqual( handle_emojis("Great ❤️🔥"),"Great")
    def test_handle_emojis_text(self):
        self.assertEqual(
            handle_emojis("Great 🔥", mode="text"),"Great :fire:")
    def test_handle_emojis_invalid_mode(self):
        with self.assertRaises(ValueError):
            handle_emojis("Great 🔥", mode="invalid")


  
    def test_invalid_inputs(self):
        functions = [
            lowercase,
            normalize_whitespace,
            remove_urls,
            remove_emails,
            remove_punctuation,
            normalize_repeating_chars,
            remove_mentions,
            remove_digits,
            remove_hashtags,
            remove_html,
            handle_emojis,
        ]

        for func in functions:
            with self.subTest(function=func.__name__):
                with self.assertRaises(TypeError):
                    func(2003)

if __name__ == "__main__":
    unittest.main()
