# Floor
floor = UsdGeom.Cube.Define(stage, "/World/Floor")           # Create > Shape > Cube
floor.CreateSizeAttr(1.0)                                    # a box with 1 m sides
UsdGeom.XformCommonAPI(floor).SetScale((4.0, 4.0, 0.1))      # the Scale field in Property: 4 m x 4 m x 10 cm
UsdGeom.XformCommonAPI(floor).SetTranslate((0.0, 0.0, -0.05))   # the Translate field: the top face is at z = 0
