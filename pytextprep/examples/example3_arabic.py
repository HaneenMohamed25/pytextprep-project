from pytextprep import Pipeline

arabic = Pipeline([("normalize_arabic", {}),
                    ("remove_punctuation", {})])
print(arabic.transform("أَهْلاً بِكُم في الـــمـعهد!!"))

