# 4편. 파일을 가져다 쓰기 (reference · defaultPrim · Variant) — 실습 파일 · 명령 모음

[English](README_en.md)

- 컵을 `cup.usda` 로 떼어 내고, `scene.usda` 가 그것을 세 번 가져옴. 이어서 컵 파일에 색 선택지를 넣고 컵마다 하나씩 고름.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 · 파일 | 내용 |
|------|------|
| `ko/build.py` | 가운데가 빈 틀. 이 편부터는 단계마다 가운데 내용 전체를 바꿔 넣음 |
| `ko/usd_tools.py` | `build.py` 가 불러 쓰는 도구 (고칠 필요 없음) |
| `ko/steps/` | 단계별로 가운데에 넣는 내용 (8 · 9단계) |
| `ko/finished/` | 단계별 결과 (`build.py` · `cup.usda` · `scene.usda` · `scene.png` · 출력) — 막히면 견주어 봄 |

## 1. 8단계: 컵을 파일로 떼어 세 번 가져오기

`build.py` 의 `# ===== 여기에 더함 =====` 과 `# ===== 여기까지 =====` 사이에 `steps/step08_reference.py` 의 내용 전체를 넣고 실행함.

```bash
cd ~/openusd_steps/05_reference/ko
~/isaacsim/python.sh build.py
head -11 cup.usda
sed -n '/def Xform "cup_pink"/,/}/p' scene.usda
```

- `cup.usda` 맨 위의 `defaultPrim = "Cup"` 은 이 파일의 대표 Prim 임.
- `scene.usda` 의 컵 하나는 `prepend references = @./cup.usda@` 와 자리(translate) 한 줄뿐임. 반지름 · 높이 · 질량은 `cup.usda` 에 있음.
- 파일 이름만 적었으므로 `cup.usda` 의 defaultPrim (`/Cup`) 이 `/World/Cups/cup_pink` 자리에 오고, 그 아래 `body` 가 따라옴.

## 2. reference 는 복사가 아님

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open 으로 `~/openusd_steps/05_reference/ko/scene.usda` 를 엶. 컵 셋이 모두 파랑임.
- 편집기에서 `cup.usda` 의 `double radius = 0.03` 을 `0.05` 로 고쳐 저장함.
- Isaac Sim 에 "Base USD files have been changed, please fetch changes." 알림이 뜸. FETCH 를 누르면 컵 셋이 함께 굵어짐. `scene.usda` 는 바꾸지 않았음.
- 다시 `0.03` 으로 되돌려 저장하고 FETCH.

## 3. 9단계: Variant 로 색 고르기

가운데 내용을 `steps/step09_variant.py` 의 내용 전체로 바꿔 넣고 실행함.

```bash
~/isaacsim/python.sh build.py
sed -n '8,14p' cup.usda
sed -n '/variantSet "color"/,$p' cup.usda
sed -n '/def Xform "cup_blue"/,/^        }/p' scene.usda
```

- `cup.usda` 에 `variantSet "color"` 가 생기고 그 안에 `pink` · `blue` · `yellow` 가 있음. 위쪽 `variants = { string color = "pink" }` 는 고르지 않았을 때의 기본임.
- `scene.usda` 의 컵마다 `variants = { string color = "..." }` 줄이 생김. 고르는 것은 가져오는 쪽임.
- 사진: 분홍 · 파랑 · 노랑 컵.

## 4. Isaac Sim 메뉴로 하기

### Variant 고르기

- `scene.usda` 를 열고 Stage 탭에서 `cup_blue` 를 고름. Property 칸을 조금 내리면 References 묶음 아래에 Variants 묶음이 있고, 그 안의 `color` 에서 `yellow` 를 고르면 컵 색이 바뀜.

### reference 넣기

- Stage 탭에서 `Cups` 를 우클릭 > Create > Xform. (위 메뉴의 Create > Xform 은 `/World` 아래에 만듦.)
- 그 `Xform` 을 고른 채 Property 칸의 Add 단추 > Reference → `cup.usda` 를 고름. Translate 를 0 · 0.12 · 0.76 으로 넣으면 컵이 하나 더 보임.
- Add > Reference 는 Prim 을 새로 만들지 않고 고른 Prim 에 reference 를 붙임. Python 의 `Xform.Define` + `AddReference` 와 같은 두 걸음임.
- File > Save As... 에서 파일 형식을 `*.usda` 로 바꾸고 `scene_gui.usda` 로 저장.

```bash
sed -n '/def Xform "Xform"/,/^        }/p' scene_gui.usda
```

- `references = @./cup.usda@` 줄이 적혀 있음. 색은 고르지 않았으므로 기본인 pink 임.
