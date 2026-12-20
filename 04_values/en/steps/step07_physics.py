# Physics
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")        # Create > Physics > Physics Scene
for shape in (floor, stand, cup):
    UsdPhysics.CollisionAPI.Apply(shape.GetPrim())           # Add > Physics > Collider
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())                 # Add > Physics > Rigid Body: only the cup moves
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)  # 100 g
