# Episode 2. A Scene Is a Tree (Prim, tree, path, type) — practice files and commands

[한국어](README.md)

- We start from one empty layer and add a few lines at a time, watching the scene grow into a tree of Prims. The files and commands used in the video are collected here in order.
- Isaac Sim 5.1 must be in `~/isaacsim`. If it is not, start with [01_setup](../01_setup/).

| Folder / file | Contents |
|------|------|
| `en/build.py` | The frame. Creates an empty Stage, saves it, and shows the Prims on the Stage, the text in the file and a picture of the scene |
| `en/usd_tools.py` | Helpers used by `build.py` (no need to edit) |
| `en/steps/` | The lines to paste into the middle of `build.py` at each step |
| `en/finished/` | Results of each step (`build.py`, `scene.usda`, `scene.png`, output) to compare against |

## 1. Run it with nothing added

```bash
cd ~/openusd_steps/03_prim_tree/en
~/isaacsim/python.sh build.py
eog scene.png
```

- There are no Prims on the Stage, and `scene.usda` has only two settings. The picture is black because there is no light.

## 2. Add lines one step at a time

Open `build.py` in an editor and paste the lines of each file below between the two marker comments in the middle of the file. After each step, save and run the commands of section 1 again.

| Step | Lines to paste | New Prim | Picture |
|------|------|------|------|
| 1 | `steps/step01_world.py` | `/World` (Xform) | black (no shape) |
| 2 | `steps/step02_lights.py` | `/World/Sky` (DomeLight), `/World/Sun` (DistantLight) | light gray (light only) |
| 3 | `steps/step03_floor.py` | `/World/Floor` (Cube) | the ground slab |
| 4 | `steps/step04_stand.py` | `/World/Stand` (Cube) | the stand on the ground |

- The single line `UsdGeom.Xform.Define(stage, "/World")` becomes the single line `def Xform "World"` in the file.
- Write the path as `/World/Sky` and, in the file, it is indented inside the braces of `World`. A Prim inside the braces is a child.

## 3. Open each step in Isaac Sim

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open, then `~/openusd_steps/03_prim_tree/en/scene.usda`. If asked to save, choose Don't Save.
- The Stage tab shows the Prims up to that step as a tree. Click a Prim and the Prim Path field in Property shows its path.

## 4. Build the same thing with menus

- File > New. The Stage tab already has `World` and `Environment`.
- With `World` selected, Create > Shape > Cube gives `/World/Cube`. Double-click the name and change it to `Floor`: `/World/Floor`.
- File > Save As..., change the file type to `*.usda`, and save as `~/usd_gui/scene.usda` (otherwise it is saved as binary `.usd`).

```bash
cd ~/usd_gui
sed -n '/^def Xform "World"/,/^}/p' scene.usda
wc -l scene.usda
head -32 scene.usda
```

- Inside `def Xform "World"` there is `def Cube "Floor"`. The remaining lines are view and render settings that Isaac Sim writes along with the scene.
