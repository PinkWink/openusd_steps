"""Building OpenUSD from scratch - tools. build.py imports this (no need to edit it).
tree(stage)   print the Prims as a tree, like the Stage window
text(path)    print the text of the saved .usda file as it is
photo(app, path, png, load=True)   open that file and save one picture (load=False: do not load payloads)
play(app, path, seconds)   open that file, run physics and print the height of the cups
"""
import os

import omni.timeline
import omni.usd
from pxr import Usd, UsdGeom

EYE, TARGET = (2.0, -2.5, 1.7), (0.0, 0.0, 0.50)          # where the picture is taken from and the point it looks at


def tree(stage):
    print("\n[Prims on the Stage]")
    for prim in stage.Traverse():
        depth = len(prim.GetPath().pathString.strip("/").split("/")) - 1
        mark = "  <- from another file" if prim.HasAuthoredReferences() or prim.HasAuthoredPayloads() else ""
        print("    " + "    " * depth + f"{prim.GetName():<14} {prim.GetTypeName() or '(over)'}{mark}")


def text(path):
    print(f"\n[contents of {os.path.basename(path)}]")
    print(open(path).read().rstrip())


def _open(app, path, load=True):
    context = omni.usd.get_context()
    context.open_stage(path, load_set=omni.usd.UsdContextInitialLoadSet.LOAD_ALL if load else omni.usd.UsdContextInitialLoadSet.LOAD_NONE)
    while context.get_stage_loading_status()[2] > 0:
        app.update()
    return context.get_stage()


def heights(stage):
    cups = [p for p in stage.Traverse() if p.GetName().lower().startswith("cup") and p.IsA(UsdGeom.Xformable)]
    return ",  ".join(f"{p.GetName()} {UsdGeom.Xformable(p).ComputeLocalToWorldTransform(Usd.TimeCode.Default()).ExtractTranslation()[2]:.3f} m"
                      for p in cups if p.GetParent().GetName() in ("World", "Cups"))


def play(app, path, seconds):
    stage = _open(app, path)
    print(f"\n[physics {seconds:g} s]  start: {heights(stage)}")
    omni.timeline.get_timeline_interface().play()
    for _ in range(int(seconds * 60)):
        app.update()
    print(f"            after {seconds:g} s: {heights(stage)}")
    omni.timeline.get_timeline_interface().stop()


def photo(app, path, png, load=True):
    import omni.replicator.core as rep
    from isaacsim.core.utils.viewports import set_camera_view
    from PIL import Image
    stage = _open(app, path, load)
    with Usd.EditContext(stage, stage.GetSessionLayer()):             # the camera goes on the session layer: it is not written to the file
        UsdGeom.Camera.Define(stage, "/PhotoCamera").CreateFocalLengthAttr(28.0)
        set_camera_view(eye=list(EYE), target=list(TARGET), camera_prim_path="/PhotoCamera")
    product = rep.create.render_product("/PhotoCamera", (1280, 720))
    picture = rep.AnnotatorRegistry.get_annotator("rgb")
    picture.attach([product])
    for _ in range(40):
        app.update()
    rep.orchestrator.step(rt_subframes=16)
    Image.fromarray(picture.get_data()[:, :, :3]).save(png)
    print(f"\n[picture] {png}")
