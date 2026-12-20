# 2편. 장면은 tree 다 (Prim · tree · path · type) — 실습 파일 · 명령 모음

[English](README_en.md)

- 빈 layer 하나에서 시작해 줄을 조금씩 더하며, 장면이 Prim 의 tree 로 자라는 것을 봄. 영상에서 쓰는 파일과 명령을 순서대로 모았음.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 · 파일 | 내용 |
|------|------|
| `ko/build.py` | 틀. 빈 Stage 를 만들고, 저장하고, Stage 의 Prim · 파일의 글자 · 장면의 사진을 보여 줌 |
| `ko/usd_tools.py` | `build.py` 가 불러 쓰는 도구 (고칠 필요 없음) |
| `ko/steps/` | 단계마다 `build.py` 의 가운데에 붙여 넣는 줄 |
| `ko/finished/` | 단계별 결과 (`build.py` · `scene.usda` · `scene.png` · 출력) — 막히면 견주어 봄 |

## 1. 아무것도 더하지 않고 실행

```bash
cd ~/openusd_steps/03_prim_tree/ko
~/isaacsim/python.sh build.py
eog scene.png
```

- Stage 에는 Prim 이 없고, `scene.usda` 에는 설정 두 줄만 있음. 빛이 없어서 사진은 검음.

## 2. 한 단계씩 줄을 더하기

`build.py` 를 편집기로 열고, `# ===== 여기에 더함 =====` 과 `# ===== 여기까지 =====` 사이에 아래 파일의 줄을 차례로 붙여 넣음. 한 단계 붙여 넣을 때마다 저장하고 1번의 명령을 다시 실행함.

| 단계 | 붙여 넣는 줄 | 생기는 Prim | 사진 |
|------|------|------|------|
| 1 | `steps/step01_world.py` | `/World` (Xform) | 검음 (모양 없음) |
| 2 | `steps/step02_lights.py` | `/World/Sky` (DomeLight) · `/World/Sun` (DistantLight) | 밝은 회색 (빛만 있음) |
| 3 | `steps/step03_floor.py` | `/World/Floor` (Cube) | 바닥판 |
| 4 | `steps/step04_stand.py` | `/World/Stand` (Cube) | 바닥 위의 음료대 |

- `UsdGeom.Xform.Define(stage, "/World")` 한 줄이 파일의 `def Xform "World"` 한 줄이 됨.
- path 를 `/World/Sky` 로 적으면 파일에서는 `World` 의 중괄호 안에 들여 써짐. 중괄호 안의 Prim 이 자식임.

## 3. 단계마다 Isaac Sim 에서 열어 보기

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open 으로 `~/openusd_steps/03_prim_tree/ko/scene.usda` 를 엶. 저장하겠느냐고 물으면 Don't Save.
- Stage 탭에 그 단계까지의 Prim 이 tree 로 보이고, Prim 을 누르면 Property 의 Prim Path 칸에 path 가 보임.

## 4. 같은 것을 메뉴로 만들기

- File > New. Stage 탭에 `World` 와 `Environment` 가 이미 있음.
- `World` 를 고른 채 Create > Shape > Cube → `/World/Cube`. 이름을 두 번 눌러 `Floor` 로 바꾸면 `/World/Floor`.
- File > Save As... 에서 파일 형식을 `*.usda` 로 바꾸고 `~/usd_gui/scene.usda` 로 저장 (바꾸지 않으면 binary `.usd` 로 저장됨).

```bash
cd ~/usd_gui
sed -n '/^def Xform "World"/,/^}/p' scene.usda
wc -l scene.usda
head -32 scene.usda
```

- `def Xform "World"` 안에 `def Cube "Floor"` 가 적혀 있음. 나머지 줄은 Isaac Sim 이 함께 적는 화면 · 렌더링 설정임.
