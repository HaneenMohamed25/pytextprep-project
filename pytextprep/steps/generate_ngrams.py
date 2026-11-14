
from pytextprep.registry import register_step,requires_str
@register_step("ngrams") 
def ngrams(tokens:list[str], n:int)->list[str] :
    """
    Generate consecutive n-grams from a list of token,
    returnS list of word tuples 
    Example:
    ngrams(["I","love","NLP"], 2) → [("I","love"), ("love","NLP")]

    """
    if not isinstance(tokens, list):
        raise TypeError(f"expected list, got {type(tokens).__name__}")
    for word in tokens:
        if not isinstance(word,str):
            raise ValueError("all words in tokens list must be string")
    if not isinstance(n, int):
           raise TypeError("n must be an integer")
    if n < 1:
        raise ValueError("n must be greater than 0")

    tokens_ngrams_list=[]
    if n>len(tokens):
        return []
    for i in range(len(tokens)-n+1):
        words_tuples=tuple(tokens[i:i+n])
        tokens_ngrams_list.append(words_tuples)
    return tokens_ngrams_list



@register_step("char_ngrams") 
@requires_str
def char_ngrams(word:str, n:int)->list[str]:
    """
        Generate consecutive character n-grams from a word
        returns list of string, where each string contains n consecutive characters.
        Example:
        char_ngrams("text", 3) → ["tex", "ext"]
    
        """
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 1:
        raise ValueError("n must be greater than 0")
    
    char_ngram_list=[]
    if n>len(word):
        return []
    for i in range(len(word)-n+1):
       words_dev=word[i:i+n]
       char_ngram_list.append(words_dev)
    return char_ngram_list


