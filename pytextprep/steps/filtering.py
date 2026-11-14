
from pytextprep.registry import register_step,requires_str
from importlib.resources import files


STOPWORDS_FILE = files("pytextprep").joinpath("resources", "stopwords_en.txt")

def load_stopwords():
    content=STOPWORDS_FILE.read_text(encoding="utf-8")
    
    return content.splitlines()

@register_step("remove_stopwords")
@requires_str
def remove_stopwords(text:str, custom_words:list[str] | None =None, extra_only:bool=False)->str:
    """
    Remove stopwords, Uses the built-in English list plus custom_words; 
    extra_only=True uses only the custom list. Keeps negations (not, no, nor)
    Example:
    "This is not a good movie" → "not good movie"

    """
    custom_words = [word.lower() for word in (custom_words or [])]

    if extra_only:
        stopwords = custom_words
    else:
        stopwords = [word.lower() for word in load_stopwords()]
        stopwords.extend(custom_words)

    negations = ["not", "no", "nor"]

    words = text.split()

    filtered_words = []
    for word in words:
        if word.lower() not in stopwords:
            filtered_words.append(word)
        elif word.lower() in negations:
            filtered_words.append(word)

    return " ".join(filtered_words)
    


CONTRACTIONS_FILE = files("pytextprep").joinpath("resources", "contractions_en.tsv")

def load_contractions():
    content=CONTRACTIONS_FILE.read_text(encoding="utf-8")
    d={}
    for line in content.splitlines():
        key,value=line.split("\t")
        d[key.lower()]=value

    return d


@register_step("expand_contractions")
@requires_str
def expand_contractions(text:str)->str:
    """
    Expand the contractions
    Example:
    "Don't worry, I'm here" → "Do not worry, I am here"
    """
    contractions_dict = load_contractions()
    text = text.replace("’", "'")

    for word in text.split():
        if word.lower() in contractions_dict:
            if word[0].isupper():
                text = text.replace( word,contractions_dict[word.lower()].capitalize())
            else:
                text = text.replace(word, contractions_dict[word.lower()])

    return " ".join(text.split())

  