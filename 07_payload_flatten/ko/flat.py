"""top.usda 를 열어 합쳐 본 결과 (Stage) 를 파일 하나로 펼쳐 적음 (Flatten).  실행: ~/isaacsim/python.sh flat.py"""
import os

from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Usd

HERE = os.path.dirname(os.path.abspath(__file__))
stage = Usd.Stage.Open(os.path.join(HERE, "top.usda"))
stage.Export(os.path.join(HERE, "flat.usda"), addSourceFileComment=False)   # 합쳐 본 결과를 파일 하나로
print("\n[flat.usda]", os.path.getsize(os.path.join(HERE, "flat.usda")), "bytes")
app.close()
