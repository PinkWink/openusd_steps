"""Position of the middle cup in top.usda: the value you see, and the layers that gave an opinion on it, strongest first.  Run: ~/isaacsim/python.sh value_source.py"""
import os

from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Usd

HERE = os.path.dirname(os.path.abspath(__file__))
stage = Usd.Stage.Open(os.path.join(HERE, "top.usda"))
attr = stage.GetPrimAtPath("/World/Cups/cup_blue").GetAttribute("xformOp:translate")

print("\n[value you see]", attr.Get())
print("[layers with an opinion (strongest first)]")
for spec in attr.GetPropertyStack():
    print("   ", spec.layer.GetDisplayName(), "=", spec.default)
app.close()
