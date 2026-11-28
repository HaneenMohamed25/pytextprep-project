import difflib
import inspect
from .registry import get_step,available_steps
from .exceptions import UnknownStepError,InvalidStepParamsError

class Pipeline:
     """
     Pipeline to run steps in sequence
     Example:
     
        nlp_pipeline = Pipeline([
            ("remove_urls", {}),
            ("expand_contractions", {}),
            ("remove_punctuation", {"keep_emojis": False}),
            ("remove_stopwords", {"custom_words": ["check"]}),
            ("lowercase", {}),
        
        ])
        processed_text = nlp_pipeline.transform("I don't like spam emails! Visit https://test.com right NOW.")
     """
     def __init__(self, steps:list[tuple[str, dict]])->None:
          self.steps=steps.copy()
          self.validated_steps = []
          for step_name,param in self.steps:
              if not isinstance(param, dict):
                raise InvalidStepParamsError(f"Parameters for {step_name!r} must be a dictionary")
              
              if step_name in available_steps():
                    func=get_step(step_name)
                    sig=inspect.signature(func)
                    for parameter in param:  
                        if parameter not in sig.parameters:
                            raise InvalidStepParamsError(f"{step_name}() got an unexpected parameter {parameter!r}")
                    try:
                        sig.bind("sample text", **param)
                        self.validated_steps.append((step_name,param.copy(),func))
                    except TypeError as e:
                        raise InvalidStepParamsError(f"{step_name}() {e}") from None 
                          
              else:
                   result = difflib.get_close_matches(step_name,available_steps(),n=1)
                   if result:
                      raise UnknownStepError(f"{step_name!r} is not a step. Did you mean {result[0]!r}?")
                   else:
                        raise UnknownStepError(f"{step_name!r} is not a step.")
      
     def __repr__(self)->str:
          """Return a readable representation of the pipeline"""
          return  f"Pipeline(steps={self.steps!r})"

     def transform (self,text:str)->str:
          """Apply all pipeline steps to one text.

          Example:
            pipeline.transform("HELLO")
           
          """
          if not isinstance(text, str):
               raise TypeError(f"expected str, got {type(text).__name__}")
          user_text=text
          for x_tuple in self.validated_steps:
              step_name, param, func=x_tuple
              user_text=func(user_text,**param)
          return user_text
               
     def transform_batch(self,text:list[str])->list[str]:
        """Apply the pipeline to a list of texts.

        Example:
            pipeline.transform_batch(["I don't like spam emails! Visit https://test.com right NOW.", "GOODBYE"])
        """
        if not isinstance(text, list):
          raise TypeError(f"expected list, got {type(text).__name__}")

        user_text_list=[]
        for i in text:
            user_text_list.append(self.transform(i))
        return user_text_list
   