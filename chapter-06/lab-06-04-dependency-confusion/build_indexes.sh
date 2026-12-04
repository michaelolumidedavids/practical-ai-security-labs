#!/usr/bin/env bash
# Lab 6.4: build two tiny package indexes on this machine.
#   private_index/ = your company's internal index (acme-ml-utils 1.0.0)
#   public_index/  = a public index where an attacker uploaded acme-ml-utils 99.0.0
set -euo pipefail
make_pkg () {   # make_pkg <version> <message> <index_dir>
  local ver="$1" msg="$2" index="$3" src
  src="$(mktemp -d)"
  mkdir -p "$src/acme_ml_utils"
  cat > "$src/pyproject.toml" <<TOML
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
[project]
name = "acme-ml-utils"
version = "$ver"
TOML
  echo "print('$msg')" > "$src/acme_ml_utils/__init__.py"
  mkdir -p "$index/acme-ml-utils"
  pip wheel -q --no-deps -w "$index/acme-ml-utils" "$src"
  rm -rf "$src"
}
rm -rf private_index public_index
make_pkg 1.0.0  "acme-ml-utils 1.0.0: the real internal package" private_index
make_pkg 99.0.0 "!!! acme-ml-utils 99.0.0 from the PUBLIC index: attacker code ran !!!" public_index
find private_index public_index -name "*.whl"
