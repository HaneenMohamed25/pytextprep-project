from .pipeline import Pipeline

from .steps import cleaning
from .steps import tokenize
from .steps import filtering
from .steps import slang
from .steps import generate_ngrams
from .steps import accents
from .steps import lemmatizer
from .steps import normalize_arabic

from .steps.cleaning import (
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
)

from .steps.filtering import remove_stopwords,expand_contractions
from .steps.tokenize import word_tokenize, sent_tokenize
from .steps.slang import normalize_slang
from .steps.generate_ngrams import ngrams,char_ngrams
from .steps.accents import remove_accents
from .steps.normalize_arabic import normalize_arabic
from .steps.lemmatizer import lemmatize
from .cleaner import TextCleaner

 
__version__ = "0.1.0"