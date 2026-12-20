# 물리
UsdPhysics.Scene.Define(stage, "/World/PhysicsScene")        # Create > Physics > Physics Scene
for shape in (floor, stand, cup):
    UsdPhysics.CollisionAPI.Apply(shape.GetPrim())           # Add > Physics > Collider
UsdPhysics.RigidBodyAPI.Apply(cup.GetPrim())                 # Add > Physics > Rigid Body: 컵만 움직임
UsdPhysics.MassAPI.Apply(cup.GetPrim()).CreateMassAttr(0.1)  # 100 g
