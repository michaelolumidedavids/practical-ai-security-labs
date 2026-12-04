#!/usr/bin/env bash
# Practical AI Security Specialist: install every lab tool on Ubuntu 24.04 in one go.
#
# Run it as your normal user (NOT with sudo). It asks for your password when needed:
#     bash ~/aisec/labs/setup/install_all.sh
#
# It is safe to run again: finished parts are skipped or simply re-checked.
# It needs about 15 GB of free disk and a working internet connection,
# and takes 30 to 60 minutes depending on your connection.
set -euo pipefail

LABS="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AISEC="$HOME/aisec"
LOG="$AISEC/install_all.log"
mkdir -p "$AISEC"
exec > >(tee -a "$LOG") 2>&1

step() { printf '\n========== %s ==========\n' "$*"; }

if [ "$(id -u)" -eq 0 ]; then
  echo "Please run this as your normal user, without sudo:  bash $0"
  exit 1
fi
. /etc/os-release
if [ "${VERSION_ID:-}" != "24.04" ]; then
  echo "WARNING: these labs were tested on Ubuntu 24.04. You have ${PRETTY_NAME:-an unknown system}."
fi
echo "Lab files: $LABS"
echo "Log file:  $LOG"

step "1/8 Ubuntu packages"
sudo add-apt-repository -y universe
sudo add-apt-repository -y multiverse          # nikto lives here
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get -y upgrade
sudo DEBIAN_FRONTEND=noninteractive apt-get -y install \
  python3 python3-venv python3-pip python3-dev build-essential \
  git curl wget unzip jq graphviz openssl \
  docker.io docker-compose-v2 nmap nikto \
  libreoffice-calc gnome-text-editor

step "2/8 Docker"
sudo systemctl enable --now docker
NEED_RELOGIN=0
if ! id -nG "$USER" | tr ' ' '\n' | grep -qx docker; then
  sudo usermod -aG docker "$USER"
  NEED_RELOGIN=1
fi

step "3/8 Ollama and the llama3.2:3b model (about 2 GB)"
if ! command -v ollama >/dev/null 2>&1; then
  curl -fsSL https://ollama.com/install.sh | sh
fi
sudo systemctl enable --now ollama || true
for _ in $(seq 1 30); do
  curl -sf http://127.0.0.1:11434/api/tags >/dev/null && break
  sleep 2
done
ollama pull llama3.2:3b

step "4/8 Main Python environment (~/aisec/venv)"
[ -x "$AISEC/venv/bin/python" ] || python3 -m venv "$AISEC/venv"
"$AISEC/venv/bin/pip" install --upgrade pip
"$AISEC/venv/bin/pip" install -r "$LABS/setup/requirements-lab.txt"

step "5/8 garak environment (~/aisec/garak-venv, CPU-only PyTorch)"
[ -x "$AISEC/garak-venv/bin/python" ] || python3 -m venv "$AISEC/garak-venv"
"$AISEC/garak-venv/bin/pip" install --upgrade pip
"$AISEC/garak-venv/bin/pip" install torch --index-url https://download.pytorch.org/whl/cpu
"$AISEC/garak-venv/bin/pip" install -r "$LABS/setup/requirements-garak.txt"

step "6/8 LLM Guard environment (~/aisec/guard-venv, CPU-only PyTorch)"
[ -x "$AISEC/guard-venv/bin/python" ] || python3 -m venv "$AISEC/guard-venv"
"$AISEC/guard-venv/bin/pip" install --upgrade pip
"$AISEC/guard-venv/bin/pip" install torch --index-url https://download.pytorch.org/whl/cpu
"$AISEC/guard-venv/bin/pip" install -r "$LABS/setup/requirements-guard.txt"

step "7/8 Node.js 24 (via nvm) and promptfoo 0.127.0"
export NVM_DIR="$HOME/.nvm"
if [ ! -s "$NVM_DIR/nvm.sh" ]; then
  curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | bash
fi
set +u                                   # nvm uses unset variables
. "$NVM_DIR/nvm.sh"
nvm install 24
nvm alias default 24
set -u
npx -y promptfoo@0.127.0 --version

step "8/8 Container images (Trivy, Syft, Grype)"
# sudo is used here because the docker group only applies after you log in again.
bash "$LABS/setup/pull_images.sh" --sudo

step "Done"
echo "Everything is installed. Next:"
if [ "$NEED_RELOGIN" -eq 1 ]; then
  echo "  1. Log out of Ubuntu and log back in (this activates Docker without sudo)."
  echo "  2. Open a terminal and run:  bash ~/aisec/labs/setup/check_setup.sh"
else
  echo "  Open a new terminal and run:  bash ~/aisec/labs/setup/check_setup.sh"
fi
