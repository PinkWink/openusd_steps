# Episode 6. Loading Later, and Looking at the Whole (payload, Flatten) — practice files and commands

[한국어](README.md)

- We split the stand off into `stand.usda`, bring it in as a payload, and see the scene with it unloaded. Then we write the composed result of all five files out as one file, `flat.usda`.
- Isaac Sim 5.1 must be in `~/isaacsim`. If not, start from [01_setup](../01_setup/README_en.md).

| Folder / file | Contents |
|------|------|
| `en/build.py` | A frame with an empty middle. Replace the whole middle part |
| `en/usd_tools.py` | Helpers used by `build.py` (no need to edit) |
| `en/steps/step11_payload.py` | What goes in the middle for step 11 |
| `en/flat.py` | Opens `top.usda` and writes the composed result to `flat.usda` |
| `en/finished/` | Results (`build.py`, the five usda files, `flat.usda`, `scene.png`, `noload.png`, output) — compare when stuck |

## 1. Step 11: bring the stand in as a payload

Put the whole content of `steps/step11_payload.py` between `# ===== add here =====` and `# ===== up to here =====` in `build.py`, then run it.

```bash
cd ~/openusd_steps/07_payload_flatten/en
~/isaacsim/python.sh build.py
ls *.usda
sed -n '/def Xform "Site"/,/}/p' scene.usda
cat stand.usda
```

- There are now five files: `top.usda`, `rearrange.usda`, `scene.usda`, `cup.usda`, `stand.usda`.
- `Site` in `scene.usda` has only one line, `prepend payload = @./stand.usda@`. It looks like a reference; only the word differs.

## 2. Unload the payload in Isaac Sim

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open `~/openusd_steps/07_payload_flatten/en/top.usda`. It looks as usual, and expanding `Site` in the Stage tab shows `Stand`.
- In the Stage tab, use the settings button at the top right > Columns > Payload to show the Payload column. Clear the checkbox on the `Site` row: the stand disappears and the three cups stay in the air. `Site` remains in the Stage tab with nothing under it.
- Check it again to bring it back. The right-click menu has no item for unloading.

## 3. Open with nothing loaded from the start

```bash
~/isaacsim/python.sh build.py --noload
```

- This writes `noload.png`: the three cups in the air with no stand.

## 4. Write it out as one file (Flatten)

```bash
~/isaacsim/python.sh flat.py
ls -l flat.usda
wc -l flat.usda
grep -c -E 'references|payload|variantSet|subLayers|over ' flat.usda
sed -n '/def Xform "cup_blue"/,/^        }/p' flat.usda
```

- `flat.usda` is 3377 bytes and 116 lines. `grep -c` prints 0: no references, payload, variantSet, subLayers or over, only `def` and values.
- `cup_blue` has translate `(0, 0.1, 0.76)` and displayColor `(0.89, 0.55, 0.04)` (yellow) from the start, because only the result of working out who won is written.
- Open `flat.usda` in Isaac Sim: the same scene, and the Layer tab shows only Root Layer.
- The flat file no longer follows changes to `cup.usda`, has no color to choose, and keeps no record of which file gave which value.

## 5. See it in a robot example

- In Isaac Sim: File > New, then Create > Robots > Franka Emika Panda Arm.
- Select `Franka` and scroll the Property panel: References (the Asset Path is an https address) and Variants (Gripper, Mesh).
- Change Gripper from `Default` to `Robotiq_2F_85` and the hand changes. This example has no payload.
