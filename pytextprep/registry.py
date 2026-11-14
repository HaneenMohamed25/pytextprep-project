
from functools import wraps
from typing import Callable, Any,List

def requires_str(func:Callable) -> Callable:
    @wraps(func)
    def checker(text:str, *args, **kwargs)->Any:
        if not isinstance(text, str):
            raise TypeError(f"expected str, got {type(text).__name__}")
        return  func(text, *args, **kwargs)

    return checker



REGISTRY = {}

def register_step(name:str) -> Callable:

    def decorator(func: Callable) -> Callable:
        REGISTRY[name] = func
        return func

    return decorator

def get_step(name:str)->Callable:
    return REGISTRY[name]

def  available_steps()->List[str]:
    return list(REGISTRY.keys())
