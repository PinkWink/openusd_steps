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
# World: 맨 위 Prim
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # 이 파일의 대표 Prim

# 빛
dome = UsdLux.DomeLight.Define(stage, "/World/Sky")           # Create > Light > Dome Light
dome.CreateIntensityAttr(250.0)
sun = UsdLux.DistantLight.Define(stage, "/World/Sun")        # Create > Light > Distant Light
sun.CreateIntensityAttr(800.0)
UsdGeom.XformCommonAPI(sun).SetRotate((50.0, 0.0, 30.0))     # Property 의 Rotate 칸

# 바닥
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # 한 변 1 m 인 상자
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # Property 의 Scale 칸: 4 m × 4 m × 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # Translate 칸: 윗면이 z = 0

# 음료대
stand = UsdGeom.Cube.Define(stage, "/World/Stand")           # Create > Shape > Cube
stand.CreateSizeAttr(1.0)
UsdGeom.XformCommonAPI(stand).SetScale((0.6, 0.4, 0.75))     # 가로 60 cm · 세로 40 cm · 높이 75 cm
UsdGeom.XformCommonAPI(stand).SetTranslate((0.0, 0.0, 0.375))   # 가운데가 높이의 절반

# 색
floor.CreateDisplayColorAttr([Gf.Vec3f(0.45, 0.45, 0.45)])   # Property 의 Display Color
stand.CreateDisplayColorAttr([Gf.Vec3f(0.74, 0.15, 0.39)])   # 분홍

# 컵 하나
cup = UsdGeom.Cylinder.Define(stage, "/World/Cup")           # Create > Shape > Cylinder
cup.CreateRadiusAttr(0.03)                                   # 반지름 3 cm
cup.CreateHeightAttr(0.09)                                   # 높이 9 cm
cup.CreateAxisAttr("Z")
cup.CreateDisplayColorAttr([Gf.Vec3f(0.06, 0.13, 0.43)])     # 파랑
UsdGeom.XformCommonAPI(cup).SetTranslate((0.0, 0.0, 0.895))  # 상판(0.75) 위 10 cm 에 띄워 둠

# 물리
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")        # Create > Physics > Physics Scene
for shape in (floor, stand, cup):
    UsdPhysics.CollisionAPI.Apply(shape.GetPrim())           # Add > Physics > Collider
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())                 # Add > Physics > Rigid Body: 컵만 움직임
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)  # 100 g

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
