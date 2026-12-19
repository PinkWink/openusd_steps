# 1편. 적힌 것과 보이는 것 (layer · Stage) — 실습 파일 · 명령 모음

[English](README_en.md)

- layer 는 파일에 적힌 것, Stage 는 layer 들을 합쳐 본 결과임. 영상에서 여는 파일과 입력하는 명령을 순서대로 모았음.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 | 내용 |
|------|------|
| `final/` | 완성 장면을 이루는 파일 다섯 개 (`top` · `scene` · `rearrange` · `cup` · `stand` `.usda`) |
| `step0/` | 가장 작은 layer. 빈 Stage 를 저장한 `scene.usda` |
| `ko/` | 영상에서 실행하는 짧은 script (주석 한국어) |

## 1. 파일 다섯 개 보기

```bash
cd ~/openusd_steps/02_layer_stage/final
ls
```

## 2. 가장 작은 layer 읽기

```bash
cat ../step0/scene.usda
```

- 첫 줄 `#usda 1.0` 은 이 파일이 USD 라는 표시임. 소괄호 안에는 위쪽 축(`upAxis`)과 길이 단위(`metersPerUnit`)가 적혀 있음.

## 3. 여는 파일 읽기

```bash
cat top.usda
```

- 컵도 음료대도 적혀 있지 않고, 다른 파일 두 개의 이름(`subLayers`)만 있음.

## 4. Isaac Sim 에서 열기

```bash
~/isaacsim/isaac-sim.sh
```

- `File > Open` 에서 `~/openusd_steps/02_layer_stage/final/top.usda` 를 엶.
- 오른쪽 위의 `Stage` 탭은 합쳐 본 결과(tree), `Layer` 탭은 쌓여 있는 파일을 보여 줌.
- 닫을 때 저장할지 물으면 `Don't Save` 를 고름. 저장하면 Isaac Sim 이 `top.usda` 에 설정을 더 적음.

## 5. layer stack 과 session layer 보기

- `Window > Script Editor` 를 열고, 아래를 붙여 넣은 뒤 `Run` 을 누름. ([ko/session_layer.py](ko/session_layer.py))

```python
import omni.usd
stage = omni.usd.get_context().get_stage()
for layer in stage.GetLayerStack():
    print(layer.GetDisplayName() or layer.identifier)
```

- 첫 줄의 `anon:` 으로 시작하는 것이 session layer 임. 파일이 아니고 프로그램이 켜져 있는 동안에만 있음.
- 이어서 session layer 안의 `def` 줄만 출력함. ([ko/session_layer_3.py](ko/session_layer_3.py))

```python
text = stage.GetSessionLayer().ExportToString()
for line in text.splitlines():
    if line.startswith("def"):
        print(line)
```

- 화면을 비추는 Camera 넷이 나옴. session layer 전체를 보려면 [ko/session_layer_2.py](ko/session_layer_2.py).

## 6. usda 를 usdc 로 저장해 보기

- Isaac Sim 창을 닫고 터미널에서 실행함.

```bash
cd ~/openusd_steps/02_layer_stage/final
~/isaacsim/python.sh ../ko/to_usdc.py
ls -l scene.usda scene.usdc
head -c 300 scene.usdc
```

- 마지막 쪽에 `[내용이 같은가] True` 가 나오면 됨.
- 이 장면은 1,799 bytes → 1,936 bytes 로 조금 커짐. 점이 많은 Mesh 처럼 큰 장면에서는 usdc 가 훨씬 작아짐.
