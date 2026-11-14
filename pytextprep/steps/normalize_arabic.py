import unicodedata
from pytextprep.registry import  requires_str,register_step


# @register_step("normalize_arabic") 
# @requires_str
# def normalize_arabic(text:str,taa_marbuta: bool = False)->str:
#     """
#     Removes tashkeel and tatweel ة → ه only when taa_marbuta=True
#     Example:
#     "مُحَمَّدٌ" → "محمد", "أحمد" → "احمد", "كبيـــر" → "كبير"

#     """
#     if taa_marbuta:
#         text=text.replace("ة","ه")
#     text=''.join(c for c in unicodedata.normalize('NFD', text) if unicodedata.category(c) != 'Mn')  
#     return text

@register_step("normalize_arabic") 
@requires_str
def normalize_arabic(text:str,taa_marbuta: bool = False)->str:
    """
    Removes tashkeel and tatweel ة → ه only when taa_marbuta=True
    Example:
    "مُحَمَّدٌ" → "محمد", "أحمد" → "احمد", "كبيـــر" → "كبير"

    """
    result = ""
    for char in text:
        number = ord(char)

        if 0x064B <= number <= 0x0652:
            continue
        elif number == 0x0670 or number == 0x0640:
            continue
        elif char in ["أ", "إ", "آ"]:
            result += "ا"
        elif char == "ى":
            result += "ي"
        elif char == "ة" and taa_marbuta:
            result += "ه"
        else:
            result += char

    return result


