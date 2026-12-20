# One cup
cup = UsdGeom.Cylinder.Define(stage, "/World/Cup")           # Create > Shape > Cylinder
cup.CreateRadiusAttr(0.03)                                   # radius 3 cm
cup.CreateHeightAttr(0.09)                                   # height 9 cm
cup.CreateAxisAttr("Z")
cup.CreateDisplayColorAttr([Gf.Vec3f(0.06, 0.13, 0.43)])     # blue
UsdGeom.XformCommonAPI(cup).SetTranslate((0.0, 0.0, 0.895))  # floating 10 cm above the top (0.75)
