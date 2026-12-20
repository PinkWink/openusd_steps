# World: the top Prim
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # the default Prim of this file
