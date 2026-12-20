# 컵 하나
cup = UsdGeom.Cylinder.Define(stage, "/World/Cup")           # Create > Shape > Cylinder
cup.CreateRadiusAttr(0.03)                                   # 반지름 3 cm
cup.CreateHeightAttr(0.09)                                   # 높이 9 cm
cup.CreateAxisAttr("Z")
cup.CreateDisplayColorAttr([Gf.Vec3f(0.06, 0.13, 0.43)])     # 파랑
UsdGeom.XformCommonAPI(cup).SetTranslate((0.0, 0.0, 0.895))  # 상판(0.75) 위 10 cm 에 띄워 둠
