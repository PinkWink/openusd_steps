# Episode 3. Where Do Values Live? (attribute, transform, API schema, metadata) — practice files and commands

[한국어](README.md)

- To the scene from episode 2 (World, two lights, the ground, the stand) we add color, a cup and physics, and see where each value is written in the file.
- Isaac Sim 5.1 must be in `~/isaacsim`. If it is not, start with [01_setup](../01_setup/).

| Folder / file | Contents |
|------|------|
| `en/build.py` | The frame with steps 1 to 4 of episode 2 done (World, two lights, the ground, the stand) |
| `en/usd_tools.py` | Helpers used by `build.py` (no need to edit) |
| `en/steps/` | The lines to paste into the middle of `build.py` at each step (steps 5 to 7) |
| `en/finished/` | Results of each step (`build.py`, `scene.usda`, `scene.png`, output) to compare against |

## 1. Look at the values we have now

```bash
cd ~/openusd_steps/04_values/en
~/isaacsim/python.sh build.py
sed -n '/def Cube "Stand"/,/}/p' scene.usda
head -6 scene.usda
```

- Each line inside the braces of `Stand` is an attribute (data type, name, value).
- `xformOpOrder = ["xformOp:translate", "xformOp:scale"]` is the order of the transform. It is applied from the right end of the list (scale first, then move).
- `metersPerUnit` and `upAxis` in the parentheses at the top are values about the whole file: metadata.

## 2. Add lines one step at a time

Paste each file below between the two marker comments in the middle of `build.py`, under the lines for the stand.

| Step | Lines to paste | What appears in the file | Picture |
|------|------|------|------|
| 5 | `steps/step05_color.py` | `color3f[] primvars:displayColor` (ground and stand) | gray ground, pink stand |
| 6 | `steps/step06_cup.py` | `def Cylinder "Cup"` with `radius`, `height`, `axis` | a blue cup floating 10 cm above the top |
| 7 | `steps/step07_physics.py` | `def PhysicsScene`, `prepend apiSchemas = [...]`, `float physics:mass = 0.1` | same as step 6 |

- `Apply` does not create a Prim. It attaches an API schema to a Prim that already exists. The type stays the same (the cup is still a `Cylinder`).

## 3. Run physics for two seconds

```bash
~/isaacsim/python.sh build.py --play 2
```

- The end of the output shows the height of the cup: 0.895 m at the start, 0.795 m after 2 seconds. It falls 10 cm and rests on the top of the stand.
- The value written in `scene.usda` is still the starting position.

## 4. See it in Isaac Sim

```bash
~/isaacsim/isaac-sim.sh
```

- Open `~/openusd_steps/04_values/en/scene.usda` with File > Open.
- Select a Prim and the Property panel shows the attributes from the file. Press Play and the cup falls. Press Stop and it returns to where it started.

## 5. The same thing with the menus

### Collider

- File > New, then Create > Shape > Cube. With `Cube` selected, click the Add button in the Property panel > Physics > Collider.
- A Collider section appears in the Physics group, lower in the Property panel.
- In File > Save As..., change the file type to `*.usda` and save as `~/usd_gui/collider.usda`.

```bash
cd ~/usd_gui
sed -n '/def Cube "Cube"/,/^    }/p' collider.usda
```

- The file has `prepend apiSchemas = ["PhysicsCollisionAPI", "PhysxCollisionAPI"]`. It is the same name that `CollisionAPI.Apply` writes from Python, and the menu attaches one more API for PhysX.

### Material

- Open the `scene.usda` from step 5 (pink stand). With `Stand` selected, choose Create > Materials > OmniPBR.
- `/World/Looks/OmniPBR` is created and assigned to `Stand` right away (gray at first). Change the Albedo Color of OmniPBR to 0.1, 0.6, 0.2 and it turns green.
- Save with File > Save As... as `~/usd_gui/material.usda` (do not overwrite `scene.usda`).

```bash
sed -n '/def Cube "Stand"/,/^    }/p' material.usda
```

- `rel material:binding = </World/Looks/OmniPBR>` is not a value but a line that points to another Prim: a relationship.
- The `color3f[] primvars:displayColor` line is still there, still pink. When a Material is bound, the view draws that Material.
