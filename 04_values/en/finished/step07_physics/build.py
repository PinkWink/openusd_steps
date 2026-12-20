"""Building OpenUSD from scratch - the frame.  Run: ~/isaacsim/python.sh build.py [--play 2] [--noload] [--gui]
At each step, add a few lines at "add here" in the middle and run it again."""
import os
import sys

from isaacsim import SimulationApp
app = SimulationApp({"headless": "--gui" not in sys.argv})

from pxr import Gf, Sdf, Usd, UsdGeom, UsdLux, UsdPhysics
import usd_tools as tools

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "scene.usda")
stage = Usd.Stage.CreateNew(path)                          # an empty Stage = one empty file
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)            # up = z
UsdGeom.SetStageMetersPerUnit(stage, 1.0)                  # unit = meter

# ===== add here =====
# World: the top Prim
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # the default Prim of this file

# Lights
dome = UsdLux.DomeLight.Define(stage, "/World/Sky")           # Create > Light > Dome Light
dome.CreateIntensityAttr(250.0)
sun = UsdLux.DistantLight.Define(stage, "/World/Sun")        # Create > Light > Distant Light
sun.CreateIntensityAttr(800.0)
UsdGeom.XformCommonAPI(sun).SetRotate((50.0, 0.0, 30.0))     # the Rotate field in Property

# Floor
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # a box with 1 m sides
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # the Scale field in Property: 4 m x 4 m x 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # the Translate field: the top face is at z = 0

# Drinks stand
stand = UsdGeom.Cube.Define(stage, "/World/Stand")           # Create > Shape > Cube
stand.CreateSizeAttr(1.0)
UsdGeom.XformCommonAPI(stand).SetScale((0.6, 0.4, 0.75))     # 60 cm wide, 40 cm deep, 75 cm high
UsdGeom.XformCommonAPI(stand).SetTranslate((0.0, 0.0, 0.375))   # the center is at half the height

# Color
floor.CreateDisplayColorAttr([Gf.Vec3f(0.45, 0.45, 0.45)])   # Display Color in Property
stand.CreateDisplayColorAttr([Gf.Vec3f(0.74, 0.15, 0.39)])   # pink

# One cup
cup = UsdGeom.Cylinder.Define(stage, "/World/Cup")           # Create > Shape > Cylinder
cup.CreateRadiusAttr(0.03)                                   # radius 3 cm
cup.CreateHeightAttr(0.09)                                   # height 9 cm
cup.CreateAxisAttr("Z")
cup.CreateDisplayColorAttr([Gf.Vec3f(0.06, 0.13, 0.43)])     # blue
UsdGeom.XformCommonAPI(cup).SetTranslate((0.0, 0.0, 0.895))  # floating 10 cm above the top (0.75)

# Physics
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")        # Create > Physics > Physics Scene
for shape in (floor, stand, cup):
    UsdPhysics.CollisionAPI.Apply(shape.GetPrim())           # Add > Physics > Collider
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())                 # Add > Physics > Rigid Body: only the cup moves
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)  # 100 g

# ===== up to here =====

stage.Save()
tools.tree(stage)
tools.text(path)
tools.photo(app, path, os.path.join(HERE, "scene.png"))
if "--noload" in sys.argv:                                 # how it looks when opened without loading payloads
    tools.photo(app, path, os.path.join(HERE, "noload.png"), load=False)
if "--play" in sys.argv:
    tools.play(app, path, float(sys.argv[sys.argv.index("--play") + 1]))
if "--gui" in sys.argv:
    while app.is_running():
        app.update()
app.close()
