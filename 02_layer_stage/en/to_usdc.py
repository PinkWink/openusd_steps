"""Save scene.usda (text) as scene.usdc (binary).  Run: ~/isaacsim/python.sh to_usdc.py"""
from isaacsim import SimulationApp
app = SimulationApp({"headless": True})

from pxr import Sdf

layer = Sdf.Layer.FindOrOpen("scene.usda")                 # open the layer written as text
layer.Export("scene.usdc")                                 # save the same content as binary
again = Sdf.Layer.FindOrOpen("scene.usdc")
print("\n[same content]", again.ExportToString() == layer.ExportToString())
app.close()
