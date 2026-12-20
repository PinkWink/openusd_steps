# Drinks stand
stand = UsdGeom.Cube.Define(stage, "/World/Stand")           # Create > Shape > Cube
stand.CreateSizeAttr(1.0)
UsdGeom.XformCommonAPI(stand).SetScale((0.6, 0.4, 0.75))     # 60 cm wide, 40 cm deep, 75 cm high
UsdGeom.XformCommonAPI(stand).SetTranslate((0.0, 0.0, 0.375))   # the center is at half the height
