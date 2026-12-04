#!/usr/bin/env bash
# Download the exact container images used in Chapter 6.
#     bash ~/aisec/labs/setup/pull_images.sh          (Docker works without sudo)
#     bash ~/aisec/labs/setup/pull_images.sh --sudo   (right after install, before you log in again)
set -euo pipefail
DOCKER=(docker)
[ "${1:-}" = "--sudo" ] && DOCKER=(sudo docker)

IMAGES=(
  "aquasec/trivy:0.77.0"       # vulnerability and secret scanner (Lab 6.2)
  "anchore/syft:v1.57.2"       # SBOM generator (Labs 6.1 and 6.2)
  "anchore/grype:v0.122.1"     # second vulnerability scanner (Lab 6.2)
  "python:3.12-slim"           # base image for the Lab 6.1 Dockerfile
  "hello-world"                # used to test Docker itself
)
for img in "${IMAGES[@]}"; do
  echo "== docker pull $img"
  if ! "${DOCKER[@]}" pull "$img"; then
    if [ "$img" = "aquasec/trivy:0.77.0" ]; then
      echo "   Docker Hub refused. Trying Google's mirror for Trivy..."
      "${DOCKER[@]}" pull mirror.gcr.io/aquasec/trivy:0.77.0
      "${DOCKER[@]}" tag mirror.gcr.io/aquasec/trivy:0.77.0 aquasec/trivy:0.77.0
    else
      echo "   Could not pull $img. If the message says 'toomanyrequests', wait an hour"
      echo "   or sign in with a free Docker account (docker login), then run this script again."
      exit 1
    fi
  fi
done
echo "All images downloaded."
