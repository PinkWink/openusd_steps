"""top.usda 의 가운데 컵 자리: 보이는 값과, 그 값에 의견을 낸 layer 를 강한 순서대로 출력.  실행: ~/isaacsim/python.sh value_source.py"""
import os

from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Usd

HERE = os.path.dirname(os.path.abspath(__file__))
stage = Usd.Stage.Open(os.path.join(HERE, "top.usda"))
attr = stage.GetPrimAtPath("/World/Cups/cup_blue").GetAttribute("xformOp:translate")

print("\n[보이는 값]", attr.Get())
print("[의견을 낸 layer (강한 순서)]")
for spec in attr.GetPropertyStack():
    print("   ", spec.layer.GetDisplayName(), "=", spec.default)
app.close()
