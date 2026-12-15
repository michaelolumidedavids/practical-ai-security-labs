# Everything you download for the labs

This is the complete list of software, images, models and packages the labs use, where each one
comes from, and how it gets onto your lab VM. You only download the first three rows by hand on
your own computer. Everything else is downloaded **inside the VM** by
[`install_all.sh`](install_all.sh), or by the manual commands in Lab 0.1 in Section 8.3 of the book.

All versions were checked in December 2026.

## 1. On your own computer (the host)

| What | Where to get it | Notes |
|---|---|---|
| VirtualBox 7.x (Windows, Linux, Intel Mac) | https://www.virtualbox.org/wiki/Downloads | Click the link for your host system ("Windows hosts", "Linux distributions" or "macOS / Intel hosts"). Install with the default options. |
| Ubuntu 24.04 LTS Desktop, Intel/AMD (about 6 GB) | https://releases.ubuntu.com/24.04/ubuntu-24.04.5.1-desktop-amd64.iso | Folder with all files and checksums: https://releases.ubuntu.com/24.04/ . If a newer `24.04.x` desktop file is listed there, use it; the steps are the same. |
| Checksums for the Ubuntu ISO | https://releases.ubuntu.com/24.04/SHA256SUMS | The line for `ubuntu-24.04.5.1-desktop-amd64.iso` is `4da4a0c9035da8e68a59a838674f403f0a54472c78a83b4fb7f78d03588f85a7`. |
| Apple Silicon Mac only: UTM | https://mac.getutm.app/ | Free virtual machine app for M-series Macs. |
| Apple Silicon Mac only: Ubuntu 24.04 Desktop ARM64 | https://cdimage.ubuntu.com/ubuntu/releases/noble/release/ubuntu-24.04.5-desktop-arm64.iso | Checksum line: `2be09ca883921bff6d8e6b0bfbafd13e32436553b7086f33bce3a4c5bad8bd14`. |

### Check the ISO checksum before you use it

The command prints a long hash. It must be exactly the hash shown above.

* Windows (PowerShell, in your Downloads folder): `Get-FileHash .\ubuntu-24.04.5.1-desktop-amd64.iso -Algorithm SHA256`
* macOS (Terminal, in Downloads): `shasum -a 256 ubuntu-24.04.5.1-desktop-amd64.iso`
* Linux (in Downloads): `sha256sum ubuntu-24.04.5.1-desktop-amd64.iso`

## 2. Inside the lab VM: the lab files (this repository)

| Option | Command |
|---|---|
| A. With Git (recommended, easy to update with `git pull`) | `git clone https://github.com/michaelolumidedavids/practical-ai-security-labs.git ~/aisec/labs` |
| B. As a ZIP file | `cd ~/Downloads && wget https://github.com/michaelolumidedavids/practical-ai-security-labs/archive/refs/heads/main.zip -O labs.zip && unzip -q labs.zip && mkdir -p ~/aisec && mv practical-ai-security-labs-main ~/aisec/labs` |

## 3. Inside the lab VM: everything `install_all.sh` downloads

| Step | What | Source | Size (about) |
|---|---|---|---|
| 1 | Ubuntu packages: `python3 python3-venv python3-pip python3-dev build-essential git curl wget unzip jq graphviz openssl docker.io docker-compose-v2 nmap nikto libreoffice-calc gnome-text-editor` | Ubuntu archive via `apt` | 1 GB |
| 3 | Ollama (local LLM server) | https://ollama.com/install.sh (official installer) | 0.1 GB |
| 3 | Model `llama3.2:3b` | Ollama registry via `ollama pull llama3.2:3b` | 2 GB |
| 4 | Main Python packages, exact versions in [`requirements-lab.txt`](requirements-lab.txt) | PyPI via `pip` | 1.5 GB |
| 5 | CPU-only PyTorch for garak | https://download.pytorch.org/whl/cpu | 0.9 GB |
| 5 | garak 0.18.0, [`requirements-garak.txt`](requirements-garak.txt) | PyPI | 1 GB |
| 6 | CPU-only PyTorch for LLM Guard | https://download.pytorch.org/whl/cpu | 0.9 GB |
| 6 | llm-guard 0.3.16, [`requirements-guard.txt`](requirements-guard.txt) | PyPI | 1 GB |
| 7 | nvm 0.41.0 (Node Version Manager) | https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | small |
| 7 | Node.js 24 | nodejs.org via `nvm install 24` | 0.1 GB |
| 7 | promptfoo 0.127.0 | npm registry via `npx -y promptfoo@0.127.0` | 0.3 GB |
| 8 | Docker images `aquasec/trivy:0.77.0`, `anchore/syft:v1.57.2`, `anchore/grype:v0.122.1`, `python:3.12-slim`, `hello-world` ([`pull_images.sh`](pull_images.sh)) | Docker Hub | 0.5 GB |

## 4. Downloaded later, by individual labs

| Lab | What | Source |
|---|---|---|
| 2.1 | tiktoken vocabulary files | openaipublic.blob.core.windows.net (automatic on first run) |
| 2.4 (optional) | Latest MITRE ATLAS data | `git clone --depth 1 https://github.com/mitre-atlas/atlas-data.git atlas-data-new` |
| 4.4 (optional) | Second model `qwen2.5:3b` (about 1.9 GB) | `ollama pull qwen2.5:3b` |
| 4.6 | Prompt-injection classifier model for LLM Guard | Hugging Face (automatic on first run without `--offline`) |
| 5.1 (optional) | OWASP Threat Dragon 2.6.2 desktop app | https://github.com/OWASP/threat-dragon/releases/download/v2.6.2/threat-dragon_2.6.2_amd64.deb , or use the web app at https://www.threatdragon.com/#/ |
| 6.2 | Trivy vulnerability database (about 140 MB) | Downloaded by Trivy on first run, kept in the `trivycache` Docker volume |

## 5. After installing

Run the checker. Every line must say `PASS`:

```bash
bash ~/aisec/labs/setup/check_setup.sh
```
