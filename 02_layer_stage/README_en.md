# Episode 1. What Is Written and What You See (layer · Stage) — practice files and commands

[한국어](README.md)

- A layer is what is written in a file; a Stage is the result of composing the layers. The files opened and the commands typed in the video are collected here in order.
- Isaac Sim 5.1 must be in `~/isaacsim`. If it is not, start with [01_setup](../01_setup/README_en.md).

| Folder | Contents |
|--------|----------|
| `final/` | The five files that make up the finished scene (`top` · `scene` · `rearrange` · `cup` · `stand` `.usda`) |
| `step0/` | The smallest layer: `scene.usda` saved from an empty Stage |
| `en/` | The short scripts run in the video (English comments) |

## 1. Look at the five files

```bash
cd ~/openusd_steps/02_layer_stage/final
ls
```

## 2. Read the smallest layer

```bash
cat ../step0/scene.usda
```

- The first line, `#usda 1.0`, marks the file as USD. Inside the parentheses are the up axis (`upAxis`) and the unit of length (`metersPerUnit`).

## 3. Read the file we open

```bash
cat top.usda
```

- No cup and no stand are written here, only the names of two other files (`subLayers`).

## 4. Open it in Isaac Sim

```bash
~/isaacsim/isaac-sim.sh
```

- Use `File > Open` to open `~/openusd_steps/02_layer_stage/final/top.usda`.
- At the top right, the `Stage` tab shows the composed result (a tree) and the `Layer` tab shows the stacked files.
- If it asks whether to save when closing, choose `Don't Save`. Saving makes Isaac Sim write extra settings into `top.usda`.

## 5. Look at the layer stack and the session layer

- Open `Window > Script Editor`, paste the code below, and press `Run`. ([en/session_layer.py](en/session_layer.py))

```python
import omni.usd
stage = omni.usd.get_context().get_stage()
for layer in stage.GetLayerStack():
    print(layer.GetDisplayName() or layer.identifier)
```

- The first line, starting with `anon:`, is the session layer. It is not a file and exists only while the program is running.
- Next, print only the `def` lines inside the session layer. ([en/session_layer_3.py](en/session_layer_3.py))

```python
text = stage.GetSessionLayer().ExportToString()
for line in text.splitlines():
    if line.startswith("def"):
        print(line)
```

- You get the four Cameras that show the view. To see the whole session layer, use [en/session_layer_2.py](en/session_layer_2.py).

## 6. Save usda as usdc

- Close the Isaac Sim window and run this in a terminal.

```bash
cd ~/openusd_steps/02_layer_stage/final
~/isaacsim/python.sh ../en/to_usdc.py
ls -l scene.usda scene.usdc
head -c 300 scene.usdc
```

- Near the end you should see `[same content] True`.
- This scene grows slightly, from 1,799 bytes to 1,936 bytes. For a large scene, such as a Mesh with many points, usdc is far smaller.
