# Lights
dome = UsdLux.DomeLight.Define(stage, "/World/Sky")           # Create > Light > Dome Light
dome.CreateIntensityAttr(250.0)
sun = UsdLux.DistantLight.Define(stage, "/World/Sun")        # Create > Light > Distant Light
sun.CreateIntensityAttr(800.0)
UsdGeom.XformCommonAPI(sun).SetRotate((50.0, 0.0, 30.0))     # the Rotate field in Property
