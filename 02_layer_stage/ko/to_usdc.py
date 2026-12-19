"""scene.usda (글자) 를 scene.usdc (binary) 로 저장.  실행: ~/isaacsim/python.sh to_usdc.py"""
from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Sdf

layer = Sdf.Layer.FindOrOpen("scene.usda")                 # 글자로 적힌 layer 를 엶
layer.Export("scene.usdc")                                 # 같은 내용을 binary 로 저장
again = Sdf.Layer.FindOrOpen("scene.usdc")
print("\n[내용이 같은가]", again.ExportToString() == layer.ExportToString())
app.close()
