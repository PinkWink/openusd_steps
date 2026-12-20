# OpenUSD는 어떻게 작동하는가 (How OpenUSD Works)

[English](README_en.md)

- 파일 다섯 개가 어떻게 장면 하나가 되는지를 따라가며 OpenUSD 의 작동 원리를 익히는 유튜브 강좌의 명령 · 실습 파일 모음임.
- 영상에서 입력하는 명령을 편마다 폴더 하나에 순서대로 모았음. 한 줄씩 복사해 터미널에 붙여 넣을 것.

| 편 | 폴더 | 내용 |
|----|------|------|
| 준비 | [01_setup](01_setup/) | Isaac Sim 5.1 설치 명령 |
| 1 | [02_layer_stage](02_layer_stage/) | 적힌 것과 보이는 것 (layer · Stage) |
| 2 | [03_prim_tree](03_prim_tree/) | 장면은 tree 다 (Prim · tree · path · type) |
| 3 | [04_values](04_values/) | 값은 어디에 사는가 (attribute · API schema · relationship · metadata) |
| 4 | [05_reference](05_reference/) | 파일을 가져다 쓰기 (reference · defaultPrim · Variant) |
| 5 | [06_opinions](06_opinions/) | 값이 겹치면 누가 이기나 (opinion · over · sublayer · LIVERPS) |
| 6 | [07_payload_flatten](07_payload_flatten/) | 미루기, 그리고 전체 들여다보기 (payload · Flatten) |

- 기준 환경: Ubuntu 24.04 · NVIDIA 드라이버 580 이상 · RTX 계열 GPU · Isaac Sim 5.1
- 여섯 편의 실습 파일이 모두 들어 있음.
