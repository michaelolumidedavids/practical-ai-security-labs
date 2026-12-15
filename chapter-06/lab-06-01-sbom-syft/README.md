# Lab 6.1: Generate an SBOM for a container with Syft

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | beginner |
| Folder | chapter-06/lab-06-01-sbom-syft |
| Python environment | none needed |

**Goal.** Build a container image of the Chapter 4 service and list everything inside it as a CycloneDX SBOM.

## Scenario challenge

**A customer wants our ingredients list**

A bank evaluating your ML service sends a security questionnaire that asks for a Software Bill of Materials for the container you ship. Produce one in a standard format.

**Your brief**

- Build the container image of the Chapter 4 service.
- Generate a CycloneDX SBOM with Syft.
- Find three components in the SBOM and explain why each matters.

**Done when**

- You have a valid CycloneDX SBOM file.
- You can answer "which version of Flask do you ship?" from the SBOM alone.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `app/`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-01-sbom-syft
   ls
   ```
3. Docker working without sudo. Check: `docker run --rm hello-world` must print `Hello from Docker!`. If you get "permission denied": `newgrp docker`.

## Solution walkthrough

### Step 1: Build the image

The `app/` folder holds the Chapter 4 `app.py`, its old pinned `requirements.txt` and a short Dockerfile based on `python:3.12-slim`.

```bash
$ docker build -t nonna-api:1.0 app/
```

### Step 2: Run Syft against the image

Syft runs as a container and reads the image through the Docker socket. The environment variable stops it checking online for a newer version.

```bash
$ docker run --rm -e SYFT_CHECK_FOR_APP_UPDATE=false \
    -v /var/run/docker.sock:/var/run/docker.sock \
    anchore/syft:v1.57.2 nonna-api:1.0 -o cyclonedx-json > sbom_image.cdx.json
```

### Step 3: Explore the SBOM

```bash
$ jq -r '.specVersion, (.components | length)' sbom_image.cdx.json
$ jq -r '[.components[].type] | group_by(.) | map("\(.[0]): \(length)") | .[]' sbom_image.cdx.json
$ jq -r '.components[] | select(.name=="flask" or .name=="pyyaml" or .name=="werkzeug") | .purl' sbom_image.cdx.json
```

```text
1.7
2801
application: 7
file: 2693
library: 100
operating-system: 1
pkg:pypi/flask@2.2.2
pkg:pypi/pyyaml@5.3.1
pkg:pypi/werkzeug@2.2.2
```

A tiny Flask app produced 2,801 entries: 100 libraries (Debian and Python packages), 2,693 individual files, Python 3.12.16 and OpenSSL 3.5.9 from the Debian 13.8 base. Most of what you ship is not your code.

## Troubleshooting

"permission denied ... docker.sock": run `newgrp docker` or log out and in after the `usermod` step in Lab 0.1. Your counts may differ slightly if the base image has been updated since this book was tested.

## You are done when

You have `sbom_image.cdx.json` and can answer "does this image contain pyyaml, and which version?" in one command.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.7 SBOMs, ML-BOMs, model cards and provenance: SBOMs and why customers ask for them
- Section 6.6 Frameworks: SLSA and OWASP SCVS: SLSA and SCVS

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
