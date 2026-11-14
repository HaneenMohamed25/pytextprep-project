from pytextprep.registry import  requires_str,register_step

SLANG_TABLE= {
    "u": "you",
    "r":"are",
    "ur": "your",
    "gr8": "great",
    "bc": "because",
    "brb": "be right back",
    "lol": "laughing out loud",
    "btw": "by the way",
    "omg": "oh my god",
    "idk": "i do not know",
    "tbh": "to be honest",
    "imo": "in my opinion",
    "imho": "in my humble opinion",
    "omw": "on my way",
    "tgif": "thank god it is friday",
    "smh": "shaking my head",
    "jk": "just kidding",
    "fr": "for real",
    "rn": "right now",
    "nvm": "never mind",
    "icymi": "in case you missed it",
    "hmu": "hit me up",
    "tmi": "too much information",
    "cya": "see you",
    "dm": "direct message",
    "ftw": "for the win",
    "fwiw": "for what it is worth",
    "ily": "i love you",
    "irl": "in real life",
    "lmk": "let me know",
    "nbd": "no big deal",
    "np": "no problem",
    "nsfw": "not safe for work",
    "otoh": "on the other hand",
    "rofl": "rolling on the floor laughing",
    "so": "significant other",
    "ttyl": "talk to you later",
    "yolo": "you only live once",
    "idc": "i do not care",
    "lmao": "laughing my ass off",
    "asap": "as soon as possible",
    "bff": "best friends forever",
    "wyd": "what are you doing",
    "wbu": "what about you",
    "ttfn": "ta-ta for now",
    "cu": "see you",
    "iykyk": "if you know, you know",
    "ngl": "not gonna lie",
    "fomo": "fear of missing out",
    "gg": "good game",
    "lfg": "looking for group",
    "op": "overpowered",
    "yas": "yes",
    "yall": "you all",
    "ru": "are you",
    "pls": "please",
    "plz": "please",
    "thx": "thanks",
    "ty": "thank you",
    "gtg": "got to go",
    "tnl": "talk to you later",
    "tmrw": "tomorrow",
}

@register_step("normalize_slang") 
@requires_str
def normalize_slang(text:str, table:dict[str, str] | None=None)->str:
    """
    Replaces whole-word slang from a built-in table or the user's own.
    Example:
    "u r gr8" → "you are great"

    """
    new_table = SLANG_TABLE.copy()
    if table:
        for key, value in table.items():
           new_table[key.lower()] = value
    

    words = text.split()
    for i in range(len(words)):
        clean_word = words[i].lower().strip(".,!?;:")

        if clean_word in new_table:
            punctuation = ""
            if words[i][-1] in ".,!?;:":
                punctuation = words[i][-1]
            words[i] = new_table[clean_word] + punctuation

    return " ".join(words)

