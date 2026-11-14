from pytextprep.registry import  requires_str,register_step
import re
import html
import unicodedata
import string

URL_RE=re.compile(r"(?:https?://|www\.)\S+?(?=[.,!?;:)]+(?:\s|$)|\s|$)")
EMAIL_RE = re.compile(r"[\w.%+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
MENTION_RE=re.compile( r'(?<!\w)@[A-Za-z0-9_]+')
DIGITS_RE=re.compile( r'\d+')
HASHTAGES_RE=re.compile( r'(?<!\S)#(\S+)')
EMOJI_RE = re.compile("["
        u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                           "]+")
PUNCTUATION_RE= re.compile(r"""[!"$%&'()*+,\-/:;<=>?\[\]^_`{|}~]|\.(?=\s*$)""")
HTML_RE = re.compile(r'<.*?>')


@register_step("lowercase")
@requires_str
def lowercase(text:str) ->str:
    """
    Convert all characters in the text to lowercase.

    Example:
        lowercase("NLP Rocks") -> "nlp rocks"
    """
    return text.casefold()
    


@register_step("normalize_whitespace")
@requires_str
def normalize_whitespace(text:str)-> str:
    """
    Tabs, newlines and repeated spaces become one space; ends stripped.
    Example:
    '  a\t\tb\n c ' → 'a b c'

    """
    if not text:
        return ""
    return " ".join(text.split())
   



@register_step("remove_urls")
@requires_str
def remove_urls(text:str, replace_with: str ="") ->str:
    """
    Remove urls: http://, https:// and www. links; trailing .,!?;:) stays outside the URL
    Example:
    "see www.iti.gov.eg/courses, now" → "see , now"
    """

    text=URL_RE.sub(replace_with,text)
    return " ".join(text.split())
   


@register_step("remove_emails")
@requires_str
def remove_emails(text:str, replace_with:str=""):
    """
    Remove emails form text.
    Example:
    "mail me: a.b@iti.gov.eg" → "mail me:"
    
    """
    text=EMAIL_RE.sub(replace_with,text)
    return " ".join(text.split())




@register_step("remove_punctuation")
@requires_str
def remove_punctuation(text:str, keep_emojis:bool=True)->str:
    """
      A function to remove Apostrophes,
      replace punctuation or symbol character with space, Emojis survive unless keep_emojis=False
   
       Example:
        "stop-words, don't!! 😊" → "stop words dont 😊"
       """
    if not keep_emojis:
      text=EMOJI_RE .sub("",text)
    if "'" in text:
        text=text.replace("'","")
    for char in string.punctuation:
        text = text.replace(char, " ")

    return " ".join(text.split())



@register_step("normalize_repeating_chars")  
@requires_str 
def normalize_repeating_chars(text:str, keep:int=1)->str:
    """
     Convert a letter repeated 3+ times into keep(1,2,...) copies

    Example:
      "I looove it, sooo good" → "I love it, so good"
    """

    text=re.sub( r'(\w)\1{2,}',r'\1'* keep,text)
    return " ".join(text.split())





#Bonus

@register_step("remove_mentions") 
@requires_str
def remove_mentions(text:str)->str:
    """
    Remove mentions: @user handles, but not emails
    Example:
    "thanks @iti_student!" → "thanks !"
    """
   
    text=MENTION_RE.sub("",text)
    return " ".join(text.split())
  

@register_step("remove_digits") 
@requires_str
def remove_digits(text:str)-> str:
    """
    Remove digits from text.
    Example:
    "Room 101B" → "Room B"
    """
 
    text=DIGITS_RE.sub("",text)
    return " ".join(text.split())


@register_step("remove_hashtags") 
@requires_str
def remove_hashtags(text:str, keep_word:bool=False)->str:
    """
    Remove hashtags #tag ; with keep_word=True only the # goes
    Example:
    "#2026 is here" → "is here" or "2026 is here"

    """
    if keep_word:
        return text.replace('#',"")
    
    text=HASHTAGES_RE.sub("",text)
    return " ".join(text.split())

@register_step("remove_html") 
@requires_str
def remove_html(text:str)->str:
    """
    Removes  HTML tags and decode HTML entities.
    Example:
    "<p>Fish &amp; chips</p>" → "Fish & chips"
    """
    text=HTML_RE.sub("",text)
    return html.unescape(text)




def is_emoji(char:str)->bool:
    number=ord(char)
    if ( 0x1F300<=number<=0x1FAFF) or ( 0x2600<=number<=0x27BF):
        return True
    return False

@register_step("handle_emojis") 
@requires_str
def handle_emojis(text:str, mode:str="remove")->str:
    """
    Handle emojis by deleting emojis or  replacing each emoji with its Unicode name.
    Example:
    "great 🔥" → "great" or "great :fire:"
    """
    if mode not in ("remove","text"):
          raise ValueError("mode must be 'remove' or 'text'")
    result=""
    for char in text:
        if char in ("\uFE0F", "\u200D"):
            continue    
        if is_emoji(char) and mode=="text":
            result+=" :"+unicodedata.name(char).lower().replace(" ", "_") +":"
           
        elif is_emoji(char) and mode=="remove":
            continue
        else:
            result+=char
  
    return " ".join(result.split())


