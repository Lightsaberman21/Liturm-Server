import os
from pathlib import Path
import importlib.util
import json

#WM1
#WM2
#WM3
#WM4
#WM5
#P

appdata = Path(os.environ["LOCALAPPDATA"]) / "LiturmData" / "packages" / "instpack"
configfile = Path
functions = {}

for file in appdata.glob("*py"):
  func_name = file.stem

  spec = importlib.util.spec_from_file_location(func_name, file)
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)

  if hasattr(module, func_name):
    functions[func_name] = getattr(module, func_name)
