# 5편. 값이 겹치면 누가 이기나 (opinion · over · sublayer · LIVERPS) — 실습 파일 · 명령 모음

[English](README_en.md)

- 장면 파일을 건드리지 않고, 바꿀 것만 적은 `rearrange.usda` 를 위에 쌓아 가운데 컵을 노랑으로 바꾸고 뒤로 10 cm 옮김. 쌓는 순서를 바꾸면 결과가 달라지는 것을 봄.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 · 파일 | 내용 |
|------|------|
| `ko/build.py` | 가운데가 빈 틀. 단계마다 가운데 내용 전체를 바꿔 넣음 |
| `ko/usd_tools.py` | `build.py` 가 불러 쓰는 도구 (고칠 필요 없음) |
| `ko/steps/` | 단계별로 가운데에 넣는 내용 (10 · 10b 단계) |
| `ko/value_source.py` | 값 하나에 의견을 낸 파일을 강한 순서대로 출력 |
| `ko/finished/` | 단계별 결과 (`build.py` · `cup.usda` · `scene.usda` · `rearrange.usda` · `top.usda` · `scene.png` · 출력) — 막히면 견주어 봄 |

## 1. 10단계: 바꿀 것만 적은 파일을 위에 쌓기

`build.py` 의 `# ===== 여기에 더함 =====` 과 `# ===== 여기까지 =====` 사이에 `steps/step10_sublayer.py` 의 내용 전체를 넣고 실행함.

```bash
cd ~/openusd_steps/06_opinions/ko
~/isaacsim/python.sh build.py
cat rearrange.usda
cat top.usda
```

- `rearrange.usda` 에는 `def` 가 없고 모두 `over` 임. `over` 는 Prim 을 만들지 않고, 다른 곳에 이미 있는 Prim 에 값만 얹음.
- `top.usda` 에는 Prim 이 없고 `subLayers` 목록만 있음. 앞에 적은 파일이 위에 놓이고, 같은 값이 겹치면 위에 놓인 쪽이 이김.
- 사진: 가운데 컵이 노랑이고 뒤로 10 cm 물러나 있음.

## 2. Isaac Sim 에서 보기

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open 으로 `~/openusd_steps/06_opinions/ko/top.usda` 를 엶. 가운데 컵이 노랑이고 뒤에 있음. Layer 탭의 Root Layer 아래에 `rearrange.usda` · `scene.usda` 가 쌓인 순서대로 보임.
- 같은 폴더의 `scene.usda` 를 따로 열면 가운데 컵은 파랑이고 제자리에 있음. 진 값은 지워지지 않고 가려져 있을 뿐임.
- Layer 탭의 Root Layer 아래에 보이는 `Render` · `World` 는 Isaac Sim 이 연 뒤 메모리에 적은 것이며, 저장하지 않으면 파일에 남지 않음.

## 3. 10b 단계: 순서만 바꾸기

`build.py` 의 `subLayerPaths` 줄에서 두 파일의 순서만 바꿔 저장하고 실행함 (`steps/step10b_sublayer_swapped.py` 와 같아짐).

```python
stage.GetRootLayer().subLayerPaths = ["./scene.usda", "./rearrange.usda"]
```

```bash
~/isaacsim/python.sh build.py
cat top.usda
```

- 사진: 가운데 컵이 파랑이고 제자리. `rearrange.usda` 의 내용은 그대로이고, 아래에 깔려서 졌음.

### 같은 것을 메뉴로 하기

- 10b 의 `top.usda` 를 열고 Layer 탭에서 `rearrange.usda` 를 `scene.usda` 위로 끌어 올리면, 놓는 즉시 가운데 컵이 노랑이 되어 뒤로 감.
- 다른 layer 의 줄 한가운데에 놓으면 순서가 바뀌지 않고 그 layer 안으로 들어가므로, 줄의 위쪽 가장자리에 놓음. 저장하지 않고 닫음.

## 4. 보이는 값이 어디에서 왔는지 묻기

10단계 상태(`rearrange.usda` 가 위)로 되돌려 실행한 뒤 봄.

```bash
~/isaacsim/python.sh value_source.py
```

```
[보이는 값] (0, 0.1, 0.76)
[의견을 낸 layer (강한 순서)]
    rearrange.usda = (0, 0.1, 0.76)
    scene.usda = (0, 0, 0.76)
```

- 맨 위 줄이 이긴 값임.
- Isaac Sim 에서는 Layer 탭에서 `rearrange.usda` 를 펼치면 이 파일이 의견을 적은 Prim (World > Cups > cup_blue) 만 보임.

## 5. LIVERPS

종류가 다른 의견 사이의 강한 순서 (앞이 강함): **L**ocal · **I**nherits · **V**ariantSets · r**E**locates · **R**eferences · **P**ayloads · **S**pecializes.

| 우리 컵의 값 | 적힌 곳 | 종류 |
|------|------|------|
| 자리 | `scene.usda` 에 직접 | L |
| 색 | `cup.usda` 의 Variant 안 | V |
| 반지름 | reference 로 가져온 `cup.usda` | R |

- sublayer 로 쌓은 파일은 모두 L 이고, 그 안에서는 목록의 앞에 적은 것이 강함.
