# 음료대
stand = UsdGeom.Cube.Define(stage, "/World/Stand")           # Create > Shape > Cube
stand.CreateSizeAttr(1.0)
UsdGeom.XformCommonAPI(stand).SetScale((0.6, 0.4, 0.75))     # 가로 60 cm · 세로 40 cm · 높이 75 cm
UsdGeom.XformCommonAPI(stand).SetTranslate((0.0, 0.0, 0.375))   # 가운데가 높이의 절반
