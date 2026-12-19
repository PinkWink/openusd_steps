# 1. Setup: Installing Isaac Sim 5.1 — Commands

[한국어](README.md)

- The terminal commands typed in the video, in order. Copy and paste them one block at a time.

- Open a terminal: `Ctrl` + `Alt` + `T`
- Paste into the terminal: `Ctrl` + `Shift` + `V`
- Reference environment: Ubuntu 24.04 · NVIDIA driver 580 or higher · RTX GPU
- If you already have Isaac Sim 5.1 in `~/isaacsim`, skip to step 5.

## 1. Check the GPU and driver

```bash
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv
```

- You pass if `driver_version` is 580 or higher.

### Install the driver (only if it is lower than 580 or you get `command not found`)

```bash
sudo apt update
sudo apt install -y nvidia-driver-580-open
sudo reboot
```

- RTX 50 series cards must use a driver with `-open` in its name.

## 2. Install the tools you need

```bash
sudo apt install -y git wget unzip
```

## 3. Download Isaac Sim

```bash
cd ~/Downloads
wget -c https://downloads.isaacsim.nvidia.com/isaac-sim-standalone-5.1.0-linux-x86_64.zip
ls -l isaac-sim-standalone-5.1.0-linux-x86_64.zip
```

- The download is 8.8 GB. It is complete when the size is `8768419777`. If it is smaller, run the `wget -c` line again (it resumes).

## 4. Unzip

```bash
mkdir -p ~/isaacsim
unzip -q ~/Downloads/isaac-sim-standalone-5.1.0-linux-x86_64.zip -d ~/isaacsim
cd ~/isaacsim
./post_install.sh
```

- It takes about 17 GB once unzipped. The screen may look frozen for a minute or so; just wait.

## 5. Check the install

```bash
cat ~/isaacsim/VERSION
```

- The install is done if it starts with `5.1.0`.

## 6. Get this repository

```bash
cd ~
git clone https://github.com/PinkWink/openusd_steps.git
cd ~/openusd_steps
ls
```
