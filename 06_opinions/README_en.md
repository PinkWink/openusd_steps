# Episode 5. When Values Overlap, Which One Wins? (opinion, over, sublayer, LIVERPS) — practice files and commands

[한국어](README.md)

- Without touching the scene file, we stack `rearrange.usda`, a file that holds only the changes, on top of it: the middle cup turns yellow and moves 10 cm back. Then we change the stacking order and watch the result change.
- Isaac Sim 5.1 must be in `~/isaacsim`. If not, start from [01_setup](../01_setup/README_en.md).

| Folder / file | Contents |
|------|------|
| `en/build.py` | A frame with an empty middle. For each step, replace the whole middle part |
| `en/usd_tools.py` | Helpers used by `build.py` (no need to edit) |
| `en/steps/` | What goes in the middle for each step (steps 10 and 10b) |
| `en/value_source.py` | Prints the files that gave an opinion on one value, strongest first |
| `en/finished/` | Results per step (`build.py`, `cup.usda`, `scene.usda`, `rearrange.usda`, `top.usda`, `scene.png`, output) — compare when stuck |

## 1. Step 10: stack a file that holds only the changes

Put the whole content of `steps/step10_sublayer.py` between `# ===== add here =====` and `# ===== up to here =====` in `build.py`, then run it.

```bash
cd ~/openusd_steps/06_opinions/en
~/isaacsim/python.sh build.py
cat rearrange.usda
cat top.usda
```

- `rearrange.usda` has no `def`, only `over`. `over` does not create a Prim; it puts values on a Prim that already exists somewhere else.
- `top.usda` has no Prims, only a `subLayers` list. The file written first goes on top, and where the same value overlaps, the one on top wins.
- Photo: the middle cup is yellow and 10 cm further back.

## 2. See it in Isaac Sim

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open `~/openusd_steps/06_opinions/en/top.usda`. The middle cup is yellow and further back. In the Layer tab, `rearrange.usda` and `scene.usda` appear under Root Layer in stacking order.
- Open `scene.usda` from the same folder by itself: the middle cup is blue and in its place. The losing value is not erased, only covered.
- `Render` and `World` under Root Layer are written in memory by Isaac Sim after opening; they are not in the file unless you save.

## 3. Step 10b: change only the order

In `build.py`, swap the two files in the `subLayerPaths` line, save, and run (this makes it the same as `steps/step10b_sublayer_swapped.py`).

```python
stage.GetRootLayer().subLayerPaths = ["./scene.usda", "./rearrange.usda"]
```

```bash
~/isaacsim/python.sh build.py
cat top.usda
```

- Photo: the middle cup is blue and in its place. `rearrange.usda` has the same content; it lost because it is now underneath.

### The same thing from the interface

- Open the step 10b `top.usda`, and in the Layer tab drag `rearrange.usda` above `scene.usda`. As soon as you drop it, the middle cup turns yellow and moves back.
- Dropping onto the middle of another layer's row puts it inside that layer instead of reordering, so drop on the upper edge of the row. Close without saving.

## 4. Ask where the value you see came from

Go back to the step 10 state (`rearrange.usda` on top), run it, then:

```bash
~/isaacsim/python.sh value_source.py
```

The last lines list the visible value and then the layers that gave an opinion, strongest first: `rearrange.usda = (0, 0.1, 0.76)`, then `scene.usda = (0, 0, 0.76)`.

- The top line is the value that won.
- In Isaac Sim, expand `rearrange.usda` in the Layer tab: only the Prims this file gave opinions on appear (World > Cups > cup_blue).

## 5. LIVERPS

The strength order between different kinds of opinions (earlier is stronger): **L**ocal, **I**nherits, **V**ariantSets, r**E**locates, **R**eferences, **P**ayloads, **S**pecializes.

| Value of our cup | Where it is written | Kind |
|------|------|------|
| position | directly in `scene.usda` | L |
| color | inside a Variant in `cup.usda` | V |
| radius | in `cup.usda`, brought in by reference | R |

- Files stacked as sublayers are all L, and among them the one written first in the list is stronger.
