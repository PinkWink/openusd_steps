# 3편. 값은 어디에 사는가 (attribute · transform · API schema · metadata) — 실습 파일 · 명령 모음

[English](README_en.md)

- 2편에서 만든 장면(World · 빛 둘 · 바닥 · 음료대)에 색, 컵, 물리를 더하며 값이 파일의 어디에 적히는지를 봄.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 · 파일 | 내용 |
|------|------|
| `ko/build.py` | 2편의 4단계까지 마친 틀 (World · 빛 둘 · 바닥 · 음료대) |
| `ko/usd_tools.py` | `build.py` 가 불러 쓰는 도구 (고칠 필요 없음) |
| `ko/steps/` | 단계마다 `build.py` 의 가운데에 붙여 넣는 줄 (5 ~ 7단계) |
| `ko/finished/` | 단계별 결과 (`build.py` · `scene.usda` · `scene.png` · 출력) — 막히면 견주어 봄 |

## 1. 지금의 값 보기

```bash
cd ~/openusd_steps/04_values/ko
~/isaacsim/python.sh build.py
sed -n '/def Cube "Stand"/,/}/p' scene.usda
head -6 scene.usda
```

- `Stand` 의 중괄호 안 한 줄 한 줄이 attribute 임 (자료형 · 이름 · 값).
- `xformOpOrder = ["xformOp:translate", "xformOp:scale"]` 는 변환의 순서임. 목록의 오른쪽부터 적용함 (크기를 바꾼 다음 옮김).
- 맨 위 괄호 안의 `metersPerUnit` · `upAxis` 는 파일 전체에 대한 값, metadata 임.

## 2. 한 단계씩 줄을 더하기

`build.py` 의 `# ===== 여기에 더함 =====` 과 `# ===== 여기까지 =====` 사이, 음료대 줄 아래에 차례로 붙여 넣음.

| 단계 | 붙여 넣는 줄 | 파일에 생기는 것 | 사진 |
|------|------|------|------|
| 5 | `steps/step05_color.py` | `color3f[] primvars:displayColor` (바닥 · 음료대) | 회색 바닥, 분홍 음료대 |
| 6 | `steps/step06_cup.py` | `def Cylinder "Cup"` 와 `radius` · `height` · `axis` | 상판 위 10 cm 에 뜬 파란 컵 |
| 7 | `steps/step07_physics.py` | `def PhysicsScene`, `prepend apiSchemas = [...]`, `float physics:mass = 0.1` | 6단계와 같음 |

- `Apply` 는 Prim 을 새로 만들지 않고, 있는 Prim 에 API schema 를 덧붙임. type 은 그대로임 (컵은 여전히 `Cylinder`).

## 3. 물리 2초 돌려 보기

```bash
~/isaacsim/python.sh build.py --play 2
```

- 출력 끝에 컵의 높이가 나옴: 처음 0.895 m, 2초 뒤 0.795 m. 10 cm 를 떨어져 상판 위에 얹힘.
- `scene.usda` 에 적힌 값은 처음 자리 그대로임.

## 4. Isaac Sim 에서 보기

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open 으로 `~/openusd_steps/04_values/ko/scene.usda` 를 엶.
- Prim 을 고르면 Property 칸에 파일의 attribute 가 보임. Play 를 누르면 컵이 떨어지고, Stop 을 누르면 처음 자리로 돌아감.

## 5. 같은 것을 메뉴로 하기

### Collider

- File > New → Create > Shape > Cube. `Cube` 를 고른 채 Property 칸의 Add 단추 > Physics > Collider.
- Property 칸 아래쪽 Physics 묶음에 Collider 칸이 생김.
- File > Save As... 에서 파일 형식을 `*.usda` 로 바꾸고 `~/usd_gui/collider.usda` 로 저장.

```bash
cd ~/usd_gui
sed -n '/def Cube "Cube"/,/^    }/p' collider.usda
```

- `prepend apiSchemas = ["PhysicsCollisionAPI", "PhysxCollisionAPI"]` 가 적혀 있음. Python 의 `CollisionAPI.Apply` 가 적는 것과 같은 이름이고, 메뉴는 PhysX 용 API 를 하나 더 붙임.

### Material

- 5단계까지 마친 `scene.usda` (분홍 음료대) 를 엶. `Stand` 를 고른 채 Create > Materials > OmniPBR.
- `/World/Looks/OmniPBR` 이 생기고 곧바로 `Stand` 에 입혀짐 (처음에는 회색). OmniPBR 의 Albedo Color 를 0.1 · 0.6 · 0.2 로 바꾸면 초록이 됨.
- File > Save As... 로 `~/usd_gui/material.usda` 로 저장 (`scene.usda` 에 덮어쓰지 않음).

```bash
sed -n '/def Cube "Stand"/,/^    }/p' material.usda
```

- `rel material:binding = </World/Looks/OmniPBR>` 는 값이 아니라 다른 Prim 을 가리키는 줄, relationship 임.
- `color3f[] primvars:displayColor` 줄은 분홍 그대로 남아 있음. Material 이 입혀져 있으면 화면은 그 Material 을 그림.
