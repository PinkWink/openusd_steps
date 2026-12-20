"""OpenUSD 를 처음부터 쌓아 보기 — 틀.  실행: ~/isaacsim/python.sh build.py [--play 2] [--noload] [--gui]
가운데 "여기에 더함" 자리에 단계마다 몇 줄씩 더하고 다시 실행함."""
import os
import sys

from isaacsim import SimulationApp
app = SimulationApp({"headless": "--gui" not in sys.argv})

from pxr import Gf, Sdf, Usd, UsdGeom, UsdLux, UsdPhysics
import usd_tools as tools

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "scene.usda")
stage = Usd.Stage.CreateNew(path)                          # 빈 Stage = 빈 파일 하나
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)            # 위쪽 = z
UsdGeom.SetStageMetersPerUnit(stage, 1.0)                  # 단위 = 미터

# ===== 여기에 더함 =====
# World · 빛 · 바닥 (앞에서 만든 그대로)
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # 이 파일의 대표 Prim
dome = UsdLux.DomeLight.Define(stage, "/World/Sky")           # Create > Light > Dome Light
dome.CreateIntensityAttr(250.0)
sun = UsdLux.DistantLight.Define(stage, "/World/Sun")        # Create > Light > Distant Light
sun.CreateIntensityAttr(800.0)
UsdGeom.XformCommonAPI(sun).SetRotate((50.0, 0.0, 30.0))     # Property 의 Rotate 칸
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # 한 변 1 m 인 상자
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # Property 의 Scale 칸: 4 m × 4 m × 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # Translate 칸: 윗면이 z = 0
floor.CreateDisplayColorAttr([Gf.Vec3f(0.45, 0.45, 0.45)])

# 음료대만 든 파일: stand.usda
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

# 장면에서는 불러오기를 미룰 수 있게 payload 로 가져옴
holder = UsdGeom.Xform.Define(stage, "/World/Site")
holder.GetPrim().GetPayloads().AddPayload("./stand.usda")    # Add > Payload
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")
UsdPhysics.CollisionAPI.Apply(floor.GetPrim())

# 컵만 든 파일: cup.usda
part = Usd.Stage.CreateNew(os.path.join(HERE, "cup.usda"))
UsdGeom.SetStageUpAxis(part, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(part, 1.0)
cup = UsdGeom.Xform.Define(part, "/Cup")
part.SetDefaultPrim(cup.GetPrim())                           # 가져가는 쪽이 받는 Prim
body = UsdGeom.Cylinder.Define(part, "/Cup/body")
body.CreateRadiusAttr(0.03)
body.CreateHeightAttr(0.09)
body.CreateAxisAttr("Z")
UsdGeom.XformCommonAPI(body).SetTranslate((0.0, 0.0, 0.045))   # 컵의 바닥이 z = 0
colors = cup.GetPrim().GetVariantSets().AddVariantSet("color")   # Variant 묶음 "color"
for name, rgb in (("pink", (0.74, 0.15, 0.39)), ("blue", (0.06, 0.13, 0.43)), ("yellow", (0.89, 0.55, 0.04))):
    colors.AddVariant(name)
    colors.SetVariantSelection(name)
    with colors.GetVariantEditContext():                     # 이 안에서 적은 값은 그 Variant 안에 들어감
        body.CreateDisplayColorAttr([Gf.Vec3f(*rgb)])
colors.SetVariantSelection("pink")                           # 고르지 않았을 때의 기본
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)
UsdPhysics.CollisionAPI.Apply(body.GetPrim())
part.Save()
tools.text(os.path.join(HERE, "cup.usda"))

# 컵 셋: 같은 파일을 세 번 가져오고 색만 고름
UsdGeom.Scope.Define(stage, "/World/Cups")
for name, color, x in (("cup_pink", "pink", -0.15), ("cup_blue", "blue", 0.0), ("cup_yellow", "yellow", 0.15)):
    one = UsdGeom.Xform.Define(stage, f"/World/Cups/{name}")
    one.GetPrim().GetReferences().AddReference("./cup.usda")
    one.GetPrim().GetVariantSets().GetVariantSet("color").SetVariantSelection(color)   # Property 의 Variants
    UsdGeom.XformCommonAPI(one).SetTranslate((x, 0.0, 0.76))

# 위에 얹는 파일: rearrange.usda (바꿀 것만 적음)
edit = Usd.Stage.CreateNew(os.path.join(HERE, "rearrange.usda"))
blue = edit.OverridePrim("/World/Cups/cup_blue")             # over = 새로 만들지 않고 값만 덧씀
blue.GetVariantSets().GetVariantSet("color").SetVariantSelection("yellow")
blue.CreateAttribute("xformOp:translate", Sdf.ValueTypeNames.Double3, custom=False).Set(Gf.Vec3d(0.0, 0.10, 0.76))
edit.Save()
tools.text(os.path.join(HERE, "rearrange.usda"))

# 여는 파일: top.usda (두 파일을 쌓음 · 앞에 적은 것이 위)
stage.Save()
path = os.path.join(HERE, "top.usda")
stage = Usd.Stage.CreateNew(path)
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)              # 여는 파일의 설정이 기준이 됨
UsdGeom.SetStageMetersPerUnit(stage, 1.0)
stage.GetRootLayer().subLayerPaths = ["./rearrange.usda", "./scene.usda"]
# ===== 여기까지 =====

stage.Save()
tools.tree(stage)
tools.text(path)
tools.photo(app, path, os.path.join(HERE, "scene.png"))
if "--noload" in sys.argv:                                 # payload 를 불러오지 않고 연 모습
    tools.photo(app, path, os.path.join(HERE, "noload.png"), load=False)
if "--play" in sys.argv:
    tools.play(app, path, float(sys.argv[sys.argv.index("--play") + 1]))
if "--gui" in sys.argv:
    while app.is_running():
        app.update()
app.close()
