#!/usr/bin/env bash
# Check that every lab tool is installed and working. Run as your normal user:
#     bash ~/aisec/labs/setup/check_setup.sh
# Each line prints PASS or FAIL. At the end you get a count and what to do next.
LABS="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AISEC="$HOME/aisec"
PASS=0; FAIL=0
check() {   # check "description" command...
  local name="$1"; shift
  if out=$("$@" 2>&1); then
    printf 'PASS  %-38s %s\n' "$name" "$(printf '%s' "$out" | head -1 | cut -c1-60)"
    PASS=$((PASS + 1))
  else
    printf 'FAIL  %-38s %s\n' "$name" "$(printf '%s' "$out" | tail -1 | cut -c1-60)"
    FAIL=$((FAIL + 1))
  fi
}

check "Lab files in ~/aisec/labs"     test -f "$AISEC/labs/common/llm.py"
check "Python 3.12"                   bash -c 'python3 --version | grep -q "3\.12" && python3 --version'
check "Git"                           git --version
check "jq"                            jq --version
check "Graphviz (dot)"                dot -V
check "OpenSSL"                       openssl version
check "Nmap"                          bash -c 'nmap --version | head -1'
check "Nikto"                         bash -c 'command -v nikto'
check "LibreOffice Calc"              bash -c 'command -v libreoffice'
check "GNOME Text Editor"             bash -c 'command -v gnome-text-editor'
check "Docker without sudo"           docker run --rm hello-world
check "Image aquasec/trivy:0.77.0"    docker image inspect aquasec/trivy:0.77.0 --format ok
check "Image anchore/syft:v1.57.2"    docker image inspect anchore/syft:v1.57.2 --format ok
check "Image anchore/grype:v0.122.1"  docker image inspect anchore/grype:v0.122.1 --format ok
check "Ollama service on port 11434"  bash -c 'curl -sf http://127.0.0.1:11434/api/tags >/dev/null && echo running'
check "Model llama3.2:3b"             bash -c 'curl -sf http://127.0.0.1:11434/api/tags | grep -o "llama3.2:3b" | head -1 | grep .'
check "Main venv packages"            "$AISEC/venv/bin/python" -c "import sklearn, flask, safetensors, tiktoken, pytm, yaml; print('sklearn', sklearn.__version__)"
check "Scanners in main venv"         bash -c "'$AISEC/venv/bin/modelscan' --version && '$AISEC/venv/bin/bandit' --version >/dev/null && SEMGREP_ENABLE_VERSION_CHECK=0 '$AISEC/venv/bin/semgrep' --version >/dev/null && '$AISEC/venv/bin/pip-audit' --version >/dev/null && '$AISEC/venv/bin/detect-secrets' --version >/dev/null && '$AISEC/venv/bin/model_signing' --help >/dev/null"
check "garak 0.18.0"                  bash -c "'$AISEC/garak-venv/bin/python' -c 'import garak, importlib.metadata as m; print(\"garak\", m.version(\"garak\"))'"
check "LLM Guard 0.3.16"              bash -c "'$AISEC/guard-venv/bin/python' -c 'import llm_guard, importlib.metadata as m; print(\"llm-guard\", m.version(\"llm-guard\"))'"
check "Node.js 24"                    bash -c 'export NVM_DIR="$HOME/.nvm"; . "$NVM_DIR/nvm.sh" >/dev/null; node --version | grep "^v24"'
check "LLM reachable from Python"     bash -c "cd '$AISEC/labs' && '$AISEC/venv/bin/python' -c \"from common.llm import ask; print(ask('Answer in five words.', 'What is a firewall?'))\""

echo
echo "$PASS passed, $FAIL failed."
if [ "$FAIL" -eq 0 ]; then
  echo "Your lab is ready. Take the VirtualBox snapshot named clean-lab now (Lab 0.1, step 11)."
else
  echo "Fix the FAIL lines, then run this check again. Common fixes:"
  echo "  Docker without sudo  -> log out of Ubuntu and back in (or run: newgrp docker)"
  echo "  Ollama / model       -> sudo systemctl start ollama ; ollama pull llama3.2:3b"
  echo "  anything else        -> run: bash ~/aisec/labs/setup/install_all.sh  (safe to re-run)"
  exit 1
fi
