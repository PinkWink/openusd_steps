# 바닥
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # 한 변 1 m 인 상자
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # Property 의 Scale 칸: 4 m × 4 m × 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # Translate 칸: 윗면이 z = 0
