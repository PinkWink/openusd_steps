# 6편. 미루기, 그리고 전체 들여다보기 (payload · Flatten) — 실습 파일 · 명령 모음

[English](README_en.md)

- 음료대를 `stand.usda` 로 떼어 payload 로 가져오고, 불러오기를 끈 모습을 봄. 이어서 파일 다섯 개를 합쳐 본 결과를 `flat.usda` 하나로 펼쳐 적음.
- Isaac Sim 5.1 이 `~/isaacsim` 에 있어야 함. 없으면 [01_setup](../01_setup/) 부터.

| 폴더 · 파일 | 내용 |
|------|------|
| `ko/build.py` | 가운데가 빈 틀. 가운데 내용 전체를 바꿔 넣음 |
| `ko/usd_tools.py` | `build.py` 가 불러 쓰는 도구 (고칠 필요 없음) |
| `ko/steps/step11_payload.py` | 11단계에서 가운데에 넣는 내용 |
| `ko/flat.py` | `top.usda` 를 열어 합쳐 본 결과를 `flat.usda` 로 적음 |
| `ko/finished/` | 결과 (`build.py` · usda 다섯 개 · `flat.usda` · `scene.png` · `noload.png` · 출력) — 막히면 견주어 봄 |

## 1. 11단계: 음료대를 payload 로 가져오기

`build.py` 의 `# ===== 여기에 더함 =====` 과 `# ===== 여기까지 =====` 사이에 `steps/step11_payload.py` 의 내용 전체를 넣고 실행함.

```bash
cd ~/openusd_steps/07_payload_flatten/ko
~/isaacsim/python.sh build.py
ls *.usda
sed -n '/def Xform "Site"/,/}/p' scene.usda
cat stand.usda
```

- 파일이 다섯 개가 됨: `top.usda` · `rearrange.usda` · `scene.usda` · `cup.usda` · `stand.usda`.
- `scene.usda` 의 `Site` 에는 `prepend payload = @./stand.usda@` 한 줄만 있음. reference 와 모양이 같고 낱말만 다름.

## 2. Isaac Sim 에서 payload 끄기

```bash
~/isaacsim/isaac-sim.sh
```

- File > Open 으로 `~/openusd_steps/07_payload_flatten/ko/top.usda` 를 엶. 평소와 같은 모습이고, Stage 탭에서 `Site` 를 펼치면 `Stand` 가 있음.
- Stage 탭 오른쪽 위 설정 단추 > Columns > Payload 를 켜면 Payload 열이 생김. `Site` 줄의 체크를 끄면 음료대가 사라지고 컵 셋이 떠 있음. `Site` 는 Stage 탭에 남고 그 아래만 빔.
- 다시 체크하면 돌아옴. 우클릭 메뉴에는 끄는 항목이 없음.

## 3. 처음부터 불러오지 않고 열기

```bash
~/isaacsim/python.sh build.py --noload
```

- `noload.png` 가 생김: 음료대 없이 컵 셋이 떠 있는 사진.

## 4. 하나로 펼치기 (Flatten)

```bash
~/isaacsim/python.sh flat.py
ls -l flat.usda
wc -l flat.usda
grep -c -E 'references|payload|variantSet|subLayers|over ' flat.usda
sed -n '/def Xform "cup_blue"/,/^        }/p' flat.usda
```

- `flat.usda` 는 3377 bytes · 116줄. `grep -c` 는 0 — references · payload · variantSet · subLayers · over 가 하나도 없고 `def` 와 값뿐임.
- `cup_blue` 는 처음부터 translate `(0, 0.1, 0.76)` · displayColor `(0.89, 0.55, 0.04)` (노랑) 로 적혀 있음. 누가 이겼는지를 다 계산한 결과만 남았기 때문임.
- Isaac Sim 에서 `flat.usda` 를 열면 같은 장면이고, Layer 탭에는 Root Layer 하나뿐임.
- 펼친 파일은 `cup.usda` 를 고쳐도 따라오지 않고, 색을 고를 수 없고, 어느 값을 어느 파일이 냈는지도 남지 않음.

## 5. 로봇 예제에서 보기

- Isaac Sim 에서 File > New 뒤 Create > Robots > Franka Emika Panda Arm.
- `Franka` 를 고르고 Property 칸을 내리면 References (Asset Path 가 https 주소) 와 Variants (Gripper · Mesh) 가 있음.
- Gripper 를 `Default` 에서 `Robotiq_2F_85` 로 바꾸면 손이 바뀜. 이 예제에는 payload 는 없음.
