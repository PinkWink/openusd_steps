# World: 맨 위 Prim
world = UsdGeom.Xform.Define(stage, "/World")                # Create > Xform
stage.SetDefaultPrim(world.GetPrim())                       # 이 파일의 대표 Prim
