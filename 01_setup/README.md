# 1. 준비: Isaac Sim 5.1 설치 — 명령 모음

[English](README_en.md)

- 영상에서 입력하는 터미널 명령을 순서대로 모았음. 한 줄씩 복사해 붙여 넣을 것.

- 터미널 열기: `Ctrl` + `Alt` + `T`
- 터미널에 붙여 넣기: `Ctrl` + `Shift` + `V`
- 기준 환경: Ubuntu 24.04 · NVIDIA 드라이버 580 이상 · RTX 계열 GPU
- 이미 `~/isaacsim` 에 Isaac Sim 5.1 이 있으면 5번으로 건너뜀.

## 1. GPU 와 드라이버 확인

```bash
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv
```

- `driver_version` 이 580 이상이면 통과임.

### 드라이버 설치 (580 보다 낮거나 `command not found` 일 때만)

```bash
sudo apt update
sudo apt install -y nvidia-driver-580-open
sudo reboot
```

- RTX 50 시리즈는 반드시 `-open` 이 붙은 드라이버를 씀.

## 2. 필요한 도구 설치

```bash
sudo apt install -y git wget unzip
```

## 3. Isaac Sim 내려받기

```bash
cd ~/Downloads
wget -c https://downloads.isaacsim.nvidia.com/isaac-sim-standalone-5.1.0-linux-x86_64.zip
ls -l isaac-sim-standalone-5.1.0-linux-x86_64.zip
```

- 내려받기 8.8 GB 임. 크기가 `8768419777` 이면 끝까지 받은 것임. 작으면 `wget -c` 줄을 다시 실행함 (이어받음).

## 4. 풀기

```bash
mkdir -p ~/isaacsim
unzip -q ~/Downloads/isaac-sim-standalone-5.1.0-linux-x86_64.zip -d ~/isaacsim
cd ~/isaacsim
./post_install.sh
```

- 풀면 약 17 GB 임. 1분 남짓 화면이 멈춘 것처럼 보여도 기다림.

## 5. 설치 확인

```bash
cat ~/isaacsim/VERSION
```

- `5.1.0` 으로 시작하면 설치가 끝난 것임.

## 6. 이 저장소 받기

```bash
cd ~
git clone https://github.com/PinkWink/openusd_steps.git
cd ~/openusd_steps
ls
```
