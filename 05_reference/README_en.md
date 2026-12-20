# Episode 4. Using a File from Another File (reference, defaultPrim, Variant) — practice files and commands

[한국어](README.md)

- We move the cup into `cup.usda`, and `scene.usda` brings it in three times. Then we put color choices in the cup file and pick one for each cup.
- Isaac Sim 5.1 must be in `~/isaacsim`. If not, start from [01_setup](../01_setup/README_en.md).

| Folder / file | Contents |
|------|------|
| `en/build.py` | A frame with an empty middle. From this episode on, each step replaces the whole middle part |
| `en/usd_tools.py` | Helpers that `build.py` imports (no need to edit) |
| `en/steps/` | What goes in the middle for each step (steps 8 and 9) |
| `en/finished/` | Results for each step (`build.py`, `cup.usda`, `scene.usda`, `scene.png`, output) — compare if you get stuck |

## 1. Step 8: move the cup into a file and bring it in three times

Put the whole content of `steps/step08_reference.py` between `# ===== add here =====` and `# ===== up to here =====` in `build.py`, then run it.

```bash
cd ~/openusd_steps/05_reference/en
~/isaacsim/python.sh build.py
head -11 cup.usda
sed -n '/def Xform "cup_pink"/,/}/p' scene.usda
```

- `defaultPrim = "Cup"` at the top of `cup.usda` is the default Prim of that file.
- One cup in `scene.usda` is just `prepend references = @./cup.usda@` and one line for the position (translate). Radius, height and mass are in `cup.usda`.
- Only a file name was written, so the defaultPrim of `cup.usda` (`/Cup`) lands on `/World/Cups/cup_pink`, and `body` comes along underneath.

## 2. A reference is not a copy

```bash
~/isaacsim/isaac-sim.sh
```

- Open `~/openusd_steps/05_reference/en/scene.usda` with File > Open. All three cups are blue.
- In an editor, change `double radius = 0.03` in `cup.usda` to `0.05` and save.
- Isaac Sim shows the notice "Base USD files have been changed, please fetch changes." Press FETCH and all three cups get thicker. `scene.usda` was not changed.
- Change it back to `0.03`, save, and FETCH again.

## 3. Step 9: choose colors with a Variant

Replace the middle part with the whole content of `steps/step09_variant.py` and run.

```bash
~/isaacsim/python.sh build.py
sed -n '8,14p' cup.usda
sed -n '/variantSet "color"/,$p' cup.usda
sed -n '/def Xform "cup_blue"/,/^        }/p' scene.usda
```

- `cup.usda` now has `variantSet "color"` with `pink`, `blue` and `yellow` inside. `variants = { string color = "pink" }` near the top is the default when nothing is chosen.
- Each cup in `scene.usda` gets a `variants = { string color = "..." }` line. The referencing side makes the choice.
- Picture: pink, blue and yellow cups.

## 4. With the Isaac Sim menus

### Choosing a Variant

- Open `scene.usda` and select `cup_blue` in the Stage tab. Scroll down a little in the Property panel: below the References section there is a Variants section. Choose `yellow` in `color` and the cup changes color.

### Adding a reference

- In the Stage tab, right-click `Cups` > Create > Xform. (Create > Xform in the top menu makes it under `/World`.)
- With that `Xform` selected, click the Add button in the Property panel > Reference and pick `cup.usda`. Set Translate to 0, 0.12, 0.76 and one more cup appears.
- Add > Reference does not create a new Prim. It attaches the reference to the selected Prim. These are the same two steps as `Xform.Define` + `AddReference` in Python.
- In File > Save As..., change the file type to `*.usda` and save as `scene_gui.usda`.

```bash
sed -n '/def Xform "Xform"/,/^        }/p' scene_gui.usda
```

- The file has the line `references = @./cup.usda@`. No color was chosen, so it is the default, pink.
