
from functools import wraps

from .registry import get_step, available_steps


class TextCleaner:

    def __init__(self, language="en"):
        self.language = language

    def __getattr__(self, name):

        if name not in available_steps():
            raise AttributeError(
                f"{type(self).__name__!s} has no attribute {name!r}"
            )

        func = get_step(name)

        @wraps(func)
        def step_method(*args, **kwargs):
            return func(*args, **kwargs)

        return step_method
