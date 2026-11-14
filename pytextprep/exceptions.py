class PyTextPrepError(Exception):
     """Base exception for pytextprep library"""
     pass
class UnknownStepError(PyTextPrepError):
     """Raised when a step name not in the  registry"""
     pass
class InvalidStepParamsError(PyTextPrepError):
     """Raised when wrong parameter is passed"""
     pass
