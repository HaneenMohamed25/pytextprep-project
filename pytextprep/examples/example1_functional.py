from pytextprep import remove_urls, remove_punctuation, normalize_repeating_chars

raw_input = "   Check out https://example.com!! I looove NLP #2026 😊...   "

step1 = remove_urls(raw_input)      
step2 = remove_punctuation(step1)        
step3 = normalize_repeating_chars(step2)

print(step3)
