
from pytextprep.registry import  requires_str,register_step


IRREGULAR_PLURAL_FORMS = {
    
    "children": "child",
    "men": "man",
    "women": "woman",
    "feet": "foot",
    "teeth": "tooth",
    "geese": "goose",
    "mice": "mouse",
    "lice": "louse",
    "oxen": "ox",
    "leaves": "leaf",
    "wives": "wife",
    "knives": "knife",
    "wolves": "wolf",
    "lives": "life",
    "shelves": "shelf",
    "thieves": "thief",
    "halves": "half",
    "loaves": "loaf",
    "selves": "self",
    "scarves": "scarf",
    "hooves": "hoof",
    "criteria": "criterion",
    "phenomena": "phenomenon",
    "data": "datum",
    "curricula": "curriculum",
    "memoranda": "memorandum",
    "media": "medium",
    "bacteria": "bacterium",
    "analyses": "analysis",
    "bases": "basis",
    "crises": "crisis",
    "hypotheses": "hypothesis",
    "theses": "thesis",
    "oases": "oasis",
    "diagnoses": "diagnosis",
    "parentheses": "parenthesis",
    "ellipses": "ellipsis",
    "antitheses": "antithesis",
    "synopses": "synopsis",
    "cacti": "cactus",
    "cactuses": "cactus",
    "nuclei": "nucleus",
    "nucleuses": "nucleus",
    "indices": "index",
    "indexes": "index",
    "appendices": "appendix",
    "appendixes": "appendix",
    "fungi": "fungus",
    "funguses": "fungus",
    "genera": "genus",
    "vertebrae": "vertebra",
    "vertices": "vertex",
    "matrixes": "matrix",
    "matrices": "matrix",
    "radii": "radius",
    "stimuli": "stimulus",
    "strata": "stratum",
    "corpora": "corpus",
    "larvae": "larva",
    "syllabi": "syllabus",
    "syllabuses": "syllabus",
    "formulas": "formula",
    "formulae": "formula",
    "memorandums": "memorandum",
    "referenda": "referendum",
    "libretti": "libretto",
    "tableaux": "tableau",
    "tableaus": "tableau",
    "foci": "focus",
    "focusses": "focus",
    "axes": "axis",
    "apices": "apex",
    "apexes": "apex",
    "vortices": "vortex",
    "vortexes": "vortex",
    "codices": "codex",
    "bureaux": "bureau",
    "bureaus": "bureau",
    "chateaux": "chateau",
    "chateaus": "chateau",
    "beaux": "beau",
    "concerti": "concerto",
    "concertos": "concerto",
    "opera": "opus",
    "opuses": "opus",
    "ova": "ovum",
    "phyla": "phylum",
    "fezzes": "fez",
    "quizzes": "quiz",
    "dice": "die",
    "dwarves": "dwarf",
    "dwarfs": "dwarf",
    "fishes": "fish",
    "went": "go",
    "gone": "go",
    "was": "be",
    "were": "be",
}


@register_step("lemmatize") 
@requires_str
def lemmatize(text:str)->str:
    """
    Rule based lemmatizer returning a word to its base form. 
    Handles irregular word forms and common English plural rules.

    Example:
    "emails studies classes bus" → "email study class bus"
    """
    words_list = []
    for word in text.split():
        if word in IRREGULAR_PLURAL_FORMS:
           word = IRREGULAR_PLURAL_FORMS[word]
           words_list.append(word)
           continue
        if len(word)>3 and word.endswith("ies"):
            word=word[:-3]+"y"
        elif word.endswith("es") and word[-4:-2] in ['ss','is','us']:
                    word=word[:-2]
        elif word.endswith("es") and (word[-4:-2] in ['ch','sh']):
            word=word[:-2]
        elif word.endswith("es") and (word[-3] in ['x','z'] ):
                    word=word[:-2]
        elif len(word)>2 and word.endswith("s"):
             if not (word.endswith("is") or word.endswith("ss") or word.endswith("us")):
                 word=word[:-1] 
                     
        words_list.append(word)
    return " ".join(words_list)

