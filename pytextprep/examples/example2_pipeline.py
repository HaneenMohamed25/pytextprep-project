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
