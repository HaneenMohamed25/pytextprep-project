
from pytextprep.registry import  requires_str,register_step
from typing import List
import re

PUNCTUATION_RE= re.compile(r"""[!"$%&()*+,/:;<=>?\[\]^_`{|}~]|\.(?=\s*$)|(?<!\w)['-]|['-](?!\w)""")
@register_step("word_tokenize")
@requires_str
def word_tokenize(text:str)->list[str]:
    """
    Splits text into words, keeps internal apostrophes and hyphens, drops punctuation
    Example:
    "State-of-the-art NLP, isn't it?" → ["State-of-the-art", "NLP", "isn't", "it"]
    """
    if not text:
        return []
    text=PUNCTUATION_RE.sub("",text)
    return text.split()



ABBREVIATIONS = r"\b(?:Dr|Mr|Mrs|Ms|e\.g|i\.e|etc)\."
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
@register_step("sent_tokenize")
@requires_str
def sent_tokenize(text:str)->list[str]:
    """
    Splits text into sentences,
    Splits after ., ! or ? followed by a space and a capital letter or digit
    Example:
    "Dr. Ali paid 3.5 EGP. It was cheap!" → ["Dr. Ali paid 3.5 EGP.", "It was cheap!"]
    """
    if not text:
        return []
    text=re.sub(ABBREVIATIONS,lambda m:m.group().replace(".","<DOT>"),text)
    sentences=SENTENCE_RE.split(text)
    return [s.replace("<DOT>", ".") for s in sentences]


