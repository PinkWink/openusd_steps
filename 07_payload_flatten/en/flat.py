"""Open top.usda and write the composed result (the Stage) into a single file (Flatten).  Run: ~/isaacsim/python.sh flat.py"""
import os

from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Usd

HERE = os.path.dirname(os.path.abspath(__file__))
stage = Usd.Stage.Open(os.path.join(HERE, "top.usda"))
stage.Export(os.path.join(HERE, "flat.usda"), addSourceFileComment=False)   # the composed result, in one file
print("\n[flat.usda]", os.path.getsize(os.path.join(HERE, "flat.usda")), "bytes")
app.close()
