"""OpenUSD 를 처음부터 쌓아 보기 — 도구. build.py 가 불러 씀 (고칠 필요 없음).
tree(stage)   Stage 창처럼 Prim 을 나무 모양으로 출력
text(path)    저장된 .usda 파일의 글자를 그대로 출력
photo(app, path, png, load=True)   그 파일을 열어 사진 한 장 저장 (load=False: payload 를 불러오지 않음)
play(app, path, seconds)   그 파일을 열어 물리를 돌리고 컵의 높이를 출력
"""
import os

import omni.timeline
import omni.usd
from pxr import Usd, UsdGeom

EYE, TARGET = (2.0, -2.5, 1.7), (0.0, 0.0, 0.50)          # 사진을 찍는 자리와 바라보는 점


def tree(stage):
    print("\n[Stage 의 Prim]")
    for prim in stage.Traverse():
        depth = len(prim.GetPath().pathString.strip("/").split("/")) - 1
        mark = "  ← 다른 파일에서 옴" if prim.HasAuthoredReferences() or prim.HasAuthoredPayloads() else ""
        print("    " + "    " * depth + f"{prim.GetName():<14} {prim.GetTypeName() or '(over)'}{mark}")


def text(path):
    print(f"\n[{os.path.basename(path)} 의 내용]")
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
    print(f"\n[물리 {seconds:g}초]  처음: {heights(stage)}")
    omni.timeline.get_timeline_interface().play()
    for _ in range(int(seconds * 60)):
        app.update()
    print(f"             {seconds:g}초 뒤: {heights(stage)}")
    omni.timeline.get_timeline_interface().stop()


def photo(app, path, png, load=True):
    import omni.replicator.core as rep
    from isaacsim.core.utils.viewports import set_camera_view
    from PIL import Image
    stage = _open(app, path, load)
    with Usd.EditContext(stage, stage.GetSessionLayer()):             # 카메라는 세션 레이어에: 파일에는 적히지 않음
        UsdGeom.Camera.Define(stage, "/PhotoCamera").CreateFocalLengthAttr(28.0)
        set_camera_view(eye=list(EYE), target=list(TARGET), camera_prim_path="/PhotoCamera")
    product = rep.create.render_product("/PhotoCamera", (1280, 720))
    picture = rep.AnnotatorRegistry.get_annotator("rgb")
    picture.attach([product])
    for _ in range(40):
        app.update()
    rep.orchestrator.step(rt_subframes=16)
    Image.fromarray(picture.get_data()[:, :, :3]).save(png)
    print(f"\n[사진] {png}")
