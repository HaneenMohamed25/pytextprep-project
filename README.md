
# Overview 
PyTextPrep 
An open-source Python library that cleans raw text for Natural Language Processing.It has zero runtime dependencies.The library does not rely on ready-made external NLP packages or tools such as:
NLTK,
spaCy,
emoji.
Instead, text-processing operations are implemented using Python's built-in features, regular expressions, Unicode handling, and the library's own resources and rules.This makes PyTextPrep lightweight and independent of external runtime packages.It offers two ways to work: call one cleaning function at a time, or describe a whole cleaning recipe once as a Pipeline and run it on any number of texts.

PyTextPrep offers three ways to work:
- Call one preprocessing function at a time.
- Configure a Pipeline and run it on one or more texts.
- Use the object-oriented TextCleaner interface to access registered steps as methods.

# Install from GitHub

Clone the repository:

```bash
git clone https://github.com/HaneenMohamed25/pytextprep-project.git
cd pytextprep-project
```
Install in editable mode:

```bash
python -m pip install -e .
```
# Install using pip
PyTextPrep is available on PyPI.
Install it using pip:

```bash
pip install pytextprep-hm25
```

# Requirements:

* Python 3.10 or higher.
* No external runtime dependencies are required.

# Running Tests
Rub all tests 
```bash
python -m unittest discover -s tests -v
```

###  General Example
```text
In : "I don't like spam emails! Visit https://test.com right NOW."
Out: "not like spam email visit right"
```


# pytextprep-project structure
```text
pytextprep-project/
├── pytextprep/
│   ├── __init__.py
│   ├── cleaner.py
│   ├── registry.py
│   ├── pipeline.py
│   ├── exceptions.py
│   ├── steps/
│   │   ├── __init__.py
│   │   ├── cleaning.py
│   │   ├── tokenize.py
│   │   ├── filtering.py
│   │   ├── slang.py
│   │   ├── generate_ngrams.py
│   │   ├── accents.py
│   │   ├── normalize_arabic.py
│   │   └── lemmatizer.py
│   ├── resources/
│   │   ├── stopwords_en.txt
│   │   └── contractions_en.tsv
│   └── examples/
│       ├── example1_functional.py
│       ├── example2_pipeline.py
│       └── example3_arabic.py
├── tests/
│   ├── test_cleaning.py
│   ├── test_tokenize.py
│   ├── test_filtering.py
│   ├── test_slang.py
│   ├── test_generate_ngrams.py
│   ├── test_accents.py
│   ├── test_normalize_arabic.py
│   ├── test_lemmatizer.py
│   ├── test_pipeline.py
│   ├── test_cleaner.py
│   ├── test_public_api.py
│   └── test_integration.py
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```
- `registry.py`: Registers and manages preprocessing steps.
- `cleaner.py `: Provides an object-oriented interface to registered preprocessing steps.
- `pipeline.py`: Validates and executes pipeline configurations.
- `exceptions.py`: Defines custom library exceptions.
- `steps/`: Contains individual text-processing functions.
- `resources/`: Contains built-in language resources.

### Example 1: Functional API

Every registered step can also be imported and called as a regular Python function.

```python
from pytextprep import (
    remove_urls,
    remove_punctuation,
    normalize_repeating_chars,
)

raw_input = "   Check out <https://example.com>!! I looove NLP #2026 😊...   "

step1 = remove_urls(raw_input)
step2 = remove_punctuation(step1)
step3 = normalize_repeating_chars(step2)

print(step3)
```

Output:

```text
Check out I love NLP 2026 😊
```
### Example 2: Pipeline API

The Pipeline API allows you to combine multiple preprocessing steps and execute them in sequence.

```python
from pytextprep import Pipeline

nlp_pipeline = Pipeline([
    ("remove_urls", {}),
    ("expand_contractions", {}),
    ("remove_punctuation", {"keep_emojis": False}),
    ("remove_stopwords", {"custom_words": ["check"]}),
    ("lowercase", {}),
    ("lemmatize", {}),
])

raw_text = "I don't like spam emails! Visit https://test.com right NOW."

processed_text = nlp_pipeline.transform(raw_text)

print("Raw:      ", raw_text)
print("Processed:", processed_text)
```

Output:

```text
Raw:       I don't like spam emails! Visit https://test.com right NOW.
Processed: not like spam email visit right
```

### Batch Processing
Use transform_batch() to apply the same pipeline to multiple strings:
```bash
from pytextprep import Pipeline

pipeline = Pipeline([
    ("lowercase", {}),
    ("remove_urls", {}),
])

texts = ["HELLO PYTHON", "Visit https://google.com"]
results = pipeline.transform_batch(texts)

print(results)
```

### Example 3: TextCleaner API
TextCleaner provides an object-oriented interface for accessing registered preprocessing steps as methods.
```python
from pytextprep import TextCleaner

cleaner = TextCleaner()

text = "HELLO PYTHON! Visit https://google.com"
text = cleaner.remove_urls(text)
text = cleaner.lowercase(text)

print(text)
```

Output:
```text
hello python! visit
```
The constructor accepts a language argument:

```python
cleaner = TextCleaner(language="en")
```
The built-in stopword resource currently focuses on English.

### Example 4: Arabic Text

```python
from pytextprep import Pipeline

arabic = Pipeline([
    ("normalize_arabic", {}),
    ("remove_punctuation", {}),
])

print(arabic.transform("أَهْلاً بِكُم في الـــمـعهد!!"))
```

Output:

```text
اهلا بكم في المعهد
```

## Functions

### 1. Text Cleaning and Normalization

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `lowercase` | Converts all characters to lowercase using `casefold()`. | `text` — Required | `lowercase("HELLO Python")` → `"hello python"` |
| `normalize_whitespace` | Removes extra spaces, tabs, and line breaks, leaving single spaces between words. | `text` — Required | `normalize_whitespace("hello   world")` → `"hello world"` |
| `remove_urls` | Removes URLs from the text. | `text` — Required; `replace_with=""` — Optional, replacement for each URL. | `remove_urls("Visit https://test.com")` → `"Visit"` |
| `remove_emails` | Removes email addresses from the text. | `text` — Required; `replace_with=""` — Optional, replacement for each email. | `remove_emails("Contact test@gmail.com")` → `"Contact"` |
| `remove_punctuation` | Removes punctuation marks while keeping emojis by default. | `text` — Required; `keep_emojis=True` — Optional, controls whether emojis are kept. | `remove_punctuation("Hello!", keep_emojis=False)` → `"Hello"` |
| `normalize_repeating_chars` | Reduces repeated character sequences to a chosen number of characters. | `text` — Required; `keep=1` — Optional, number of repeated characters to keep. | `normalize_repeating_chars("Soooo", keep=1)` → `"So"` |

### 2. Text Removal and Emoji Handling

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `remove_mentions` | Removes social media mentions such as `@user`. | `text` — Required | `remove_mentions("Hello @user")` → `"Hello"` |
| `remove_digits` | Removes numeric digits from the text. | `text` — Required | `remove_digits("Python 123")` → `"Python"` |
| `remove_hashtags` | Removes hashtags or keeps their words without the `#` symbol. | `text` — Required; `keep_word=False` — Optional, keeps the hashtag word when set to `True`. | `remove_hashtags("#Python", keep_word=True)` → `"Python"` |
| `remove_html` | Removes HTML tags and decodes HTML entities. | `text` — Required | `remove_html("<p>Hello &amp; welcome</p>")` → `"Hello & welcome"` |
| `handle_emojis` | Removes emojis or converts them into text labels. | `text` — Required; `mode="remove"` — Optional, accepts `"remove"` or `"text"`. | `handle_emojis("Hello 😊", mode="remove")` → `"Hello"` |

### 3. Tokenization

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `word_tokenize` | Splits text into individual words or tokens. | `text` — Required | `word_tokenize("Hello world!")` → `["Hello", "world"]` |
| `sent_tokenize` | Splits text into individual sentences. | `text` — Required | `sent_tokenize("Hello. How are you?")` → `["Hello.", "How are you?"]` |

### 4. Filtering and Contraction Expansion

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `remove_stopwords` | Removes common English stopwords and optionally custom words. | `text` — Required; `custom_words=None` — Optional, additional words to remove; `extra_only=False` — Optional, removes only custom words when `True`. | `remove_stopwords("I like Python", custom_words=["like"])` → `"like Python"`* |
| `expand_contractions` | Expands English contractions into their full forms. | `text` — Required | `expand_contractions("I don't know")` → `"I do not know"` |

### 5. Slang Normalization

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `normalize_slang` | Converts common internet slang and abbreviations into standard English words. | `text` — Required | `normalize_slang("u r gr8")` → `"you are great"` |

### 6. N-grams Generation

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `ngrams` | Generates word N-grams from the input text. | `text` — Required; `n` — Required, number of words in each N-gram. | `ngrams("I love Python", 2)` → `[("I", "love"), ("love", "Python")]` |
| `char_ngrams` | Generates character N-grams from the input text. | `text` — Required; `n` — Required, number of characters in each N-gram. | `char_ngrams("hello", 2)` → `["he", "el", "ll", "lo"]` |

### 7. Accent and Arabic Normalization

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `remove_accents` | Removes accents from Latin characters. | `text` — Required | `remove_accents("café")` → `"cafe"` |
| `normalize_arabic` | Removes Arabic diacritics and tatweel, and normalizes selected Arabic letter variants. | `text` — Required; `taa_marbuta=False` — Optional, converts `ة` to `ه` when set to `True`. | `normalize_arabic("أَهْلاً")` → `"اهلا"` |

### 8. Lemmatization

| Function | What It Does | Parameters (Required / Optional) | Example and Output |
|---|---|---|---|
| `lemmatize` | Converts supported English word forms into their base forms. | `text` — Required | `lemmatize("cats")` → `"cat"` |


## Pipeline API

| Method | Description |
|---|---|
| `Pipeline(steps)` | Creates a pipeline from registered steps and their parameters. |
| `transform(text)` | Applies all steps to one string. |
| `transform_batch(texts)` | Applies the pipeline to a list of strings. |

## TextCleaner API
| Usage | Description |
|---|---|
| `TextCleaner(language="en")` | Creates a cleaner instance. |
| `cleaner.step_name(text, **params)` | Calls a registered preprocessing step with its parameters. |

## Error Handling
PyTextPrep provides custom exceptions for common pipeline configuration errors.

| Exception | Description |
|---|---|
| `PyTextPrepError` | Base exception for library-specific errors. |
| `UnknownStepError` | Raised when a step name is not registered. |
| `InvalidStepParamsError` | Raised when invalid or unexpected parameters are provided. |
| `TypeError` | Raised when a function receives an input of an invalid type. |

Example:

```python
from pytextprep import Pipeline

Pipeline([("remove_url", {})])
```

Expected error:

```text
UnknownStepError: 'remove_url' is not a step. Did you mean 'remove_urls'?
```

Another example:

```python
Pipeline([("remove_punctuation", {"keep_emoji": False})])
```

Expected error:

```text
InvalidStepParamsError: remove_punctuation() got an unexpected parameter 'keep_emoji'
```

Invalid input example:

```python
from pytextprep import lowercase

lowercase(42)
```

Expected error:

```text
TypeError: expected str, got int
```
## Known Limitations

-The built-in stopword and contraction resources focus on English.

-Arabic normalization handles selected character variants and diacritics; it is not a complete Arabic linguistic normalization system.

-Emoji detection and conversion cover common Unicode ranges but may not handle every complex multi-codepoint emoji sequence.

-The lemmatizer supports the implemented English rules and exceptions; it is not a full linguistic lemmatization engine.

-The Pipeline is designed for transformations that accept and return strings. Tokenization and N-gram functions that return -collections are intended to be used directly as standalone functions.

-Slang normalization depends on the entries available in the built-in slang dictionary.


## License

This project is open-source and is distributed under the MIT License.

See the [LICENSE](LICENSE) file for details.

