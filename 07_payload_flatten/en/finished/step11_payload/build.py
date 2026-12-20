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
# World, lights, floor (as built before)
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # the default Prim of this file
dome = UsdLux.DomeLight.Define(stage, "/World/Sky")           # Create > Light > Dome Light
dome.CreateIntensityAttr(250.0)
sun = UsdLux.DistantLight.Define(stage, "/World/Sun")        # Create > Light > Distant Light
sun.CreateIntensityAttr(800.0)
UsdGeom.XformCommonAPI(sun).SetRotate((50.0, 0.0, 30.0))     # the Rotate field in Property
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # a box with 1 m sides
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # the Scale field in Property: 4 m x 4 m x 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # the Translate field: the top face is at z = 0
floor.CreateDisplayColorAttr([Gf.Vec3f(0.45, 0.45, 0.45)])

# a file with only the drinks stand: stand.usda
site = Usd.Stage.CreateNew(os.path.join(HERE, "stand.usda"))
UsdGeom.SetStageUpAxis(site, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(site, 1.0)
root = UsdGeom.Xform.Define(site, "/Site")
site.SetDefaultPrim(root.GetPrim())
stand = UsdGeom.Cube.Define(site, "/Site/Stand")
stand.CreateSizeAttr(1.0)
UsdGeom.XformCommonAPI(stand).SetScale((0.6, 0.4, 0.75))
UsdGeom.XformCommonAPI(stand).SetTranslate((0.0, 0.0, 0.375))
stand.CreateDisplayColorAttr([Gf.Vec3f(0.74, 0.15, 0.39)])
UsdPhysics.CollisionAPI.Apply(stand.GetPrim())
site.Save()

# in the scene, bring it in as a payload so that loading can be deferred
holder = UsdGeom.Xform.Define(stage, "/World/Site")
holder.GetPrim().GetPayloads().AddPayload("./stand.usda")    # Add > Payload
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")
UsdPhysics.CollisionAPI.Apply(floor.GetPrim())

# a file with only the cup: cup.usda
part = Usd.Stage.CreateNew(os.path.join(HERE, "cup.usda"))
UsdGeom.SetStageUpAxis(part, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(part, 1.0)
cup = UsdGeom.Xform.Define(part, "/Cup")
part.SetDefaultPrim(cup.GetPrim())                           # the Prim that the referencing side receives
body = UsdGeom.Cylinder.Define(part, "/Cup/body")
body.CreateRadiusAttr(0.03)
body.CreateHeightAttr(0.09)
body.CreateAxisAttr("Z")
UsdGeom.XformCommonAPI(body).SetTranslate((0.0, 0.0, 0.045))   # the bottom of the cup is at z = 0
colors = cup.GetPrim().GetVariantSets().AddVariantSet("color")   # the VariantSet "color"
for name, rgb in (("pink", (0.74, 0.15, 0.39)), ("blue", (0.06, 0.13, 0.43)), ("yellow", (0.89, 0.55, 0.04))):
    colors.AddVariant(name)
    colors.SetVariantSelection(name)
    with colors.GetVariantEditContext():                     # values written inside go into that Variant
        body.CreateDisplayColorAttr([Gf.Vec3f(*rgb)])
colors.SetVariantSelection("pink")                           # the default when nothing is selected
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)
UsdPhysics.CollisionAPI.Apply(body.GetPrim())
part.Save()
tools.text(os.path.join(HERE, "cup.usda"))

# three cups: bring in the same file three times and only select the color
UsdGeom.Scope.Define(stage, "/World/Cups")
for name, color, x in (("cup_pink", "pink", -0.15), ("cup_blue", "blue", 0.0), ("cup_yellow", "yellow", 0.15)):
    one = UsdGeom.Xform.Define(stage, f"/World/Cups/{name}")
    one.GetPrim().GetReferences().AddReference("./cup.usda")
    one.GetPrim().GetVariantSets().GetVariantSet("color").SetVariantSelection(color)   # Variants in Property
    UsdGeom.XformCommonAPI(one).SetTranslate((x, 0.0, 0.76))

# the file laid on top: rearrange.usda (only what changes)
edit = Usd.Stage.CreateNew(os.path.join(HERE, "rearrange.usda"))
blue = edit.OverridePrim("/World/Cups/cup_blue")             # over = do not create, only write values on top
blue.GetVariantSets().GetVariantSet("color").SetVariantSelection("yellow")
blue.CreateAttribute("xformOp:translate", Sdf.ValueTypeNames.Double3, custom=False).Set(Gf.Vec3d(0.0, 0.10, 0.76))
edit.Save()
tools.text(os.path.join(HERE, "rearrange.usda"))

# the file to open: top.usda (stacks two files; the one listed first is on top)
stage.Save()
path = os.path.join(HERE, "top.usda")
stage = Usd.Stage.CreateNew(path)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)              # the settings of the opened file are the ones used
UsdGeom.SetStageMetersPerUnit(stage, 1.0)
stage.GetRootLayer().subLayerPaths = ["./rearrange.usda", "./scene.usda"]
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
