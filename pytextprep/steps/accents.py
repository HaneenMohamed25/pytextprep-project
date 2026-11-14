import unicodedata
from pytextprep.registry import  requires_str,register_step

@register_step("remove_accents") 
@requires_str
def remove_accents(text:str)->str:
    """
    Remove accents from characters in the given text.
    Uses Unicode NFKD normalization and removes combining marks.

    Example:
       "Crème brûlée, naïve café" → "Creme brulee, naive cafe"
    """
    text = unicodedata.normalize("NFKD", text)
    result=""
    for char in text:
        if not unicodedata.combining(char):
            result+=char
    return result
               


