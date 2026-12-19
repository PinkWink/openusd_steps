import omni.usd
stage = omni.usd.get_context().get_stage()
for layer in stage.GetLayerStack():
    print(layer.GetDisplayName() or layer.identifier)
