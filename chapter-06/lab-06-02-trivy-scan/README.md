# Lab 6.2: Scan the image and the code with Trivy

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 25 minutes |
| Level | beginner |
| Tools | Trivy 0.77.0 (Docker image) |
| Folder | chapter-06/lab-06-02-trivy-scan |
| Python environment | none needed |

**Goal.** Find known vulnerabilities in the image and the source folder, catch a leaked token, and pin the scanner itself by digest.

## Scenario challenge

**Is our image already vulnerable?**

A new critical vulnerability is announced in a popular Python library. The incident manager asks: are we affected, where, and did anyone leak a token in the repository while we are at it?

**Your brief**

- Scan the image and the source folder with Trivy.
- Find the leaked token.
- Scan the SBOM instead of the image and pin the scanner by digest.

**Done when**

- You have a list of vulnerable packages with severities.
- You found the planted token.
- You can explain why pinning the scanner image matters.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `app/`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-02-trivy-scan
   ls
   ```
3. Docker working without sudo. Check: `docker run --rm hello-world` must print `Hello from Docker!`. If you get "permission denied": `newgrp docker`.
4. Internet access in the VM. Check: `curl -sI https://pypi.org | head -1` must print a line containing `200`.

## Solution walkthrough

### Step 1: Build the image and its SBOM

This lab scans the same image as Lab 6.1. The folder has its own copy of `app/`, so build the image and create the SBOM here (if you already did Lab 6.1, this takes seconds because Docker reuses the cached layers):

```bash
$ docker build -t nonna-api:1.0 app/
$ docker run --rm -e SYFT_CHECK_FOR_APP_UPDATE=false \
    -v /var/run/docker.sock:/var/run/docker.sock \
    anchore/syft:v1.57.2 nonna-api:1.0 -o cyclonedx-json > sbom_image.cdx.json
$ ls -lh sbom_image.cdx.json
```

The last command shows the SBOM file, a few megabytes in size.

### Step 2: Scan the image

The named volume `trivycache` keeps the vulnerability database between runs so it is downloaded only once.

```bash
$ docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
    -v trivycache:/root/.cache aquasec/trivy:0.77.0 \
    image --scanners vuln --severity HIGH,CRITICAL nonna-api:1.0
```

```text
Report Summary
Target                                                     Type        Vulnerabilities
nonna-api:1.0 (debian 13.8)                                debian      54
.../Flask-2.2.2.dist-info/METADATA                         python-pkg  1
.../Werkzeug-2.2.2.dist-info/METADATA                      python-pkg  2
...
```

(Output shortened.) The Debian base layer has 54 HIGH or CRITICAL findings on the day this was tested, and the old Python pins add more, including six in the old `urllib3` that `requests 2.25.0` pulls in.

### Step 3: Scan the source folder for vulnerabilities and secrets

```bash
$ docker run --rm -v trivycache:/root/.cache -v "$PWD/app":/w \
    aquasec/trivy:0.77.0 fs --scanners vuln,secret --severity HIGH,CRITICAL /w
```

```text
requirements.txt (pip)
Total: 4 (HIGH: 3, CRITICAL: 1)
flask     CVE-2023-30861  HIGH      2.2.2  fixed in 2.3.2, 2.2.5
pyyaml    CVE-2020-14343  CRITICAL  5.3.1  fixed in 5.4
werkzeug  CVE-2023-25577  HIGH      2.2.2  fixed in 2.2.3
          CVE-2024-34069  HIGH             fixed in 3.0.3

app.py (secrets)
Total: 1 (HIGH: 0, CRITICAL: 1)
CRITICAL: HuggingFace (hugging-face-access-token)
 app.py:13
  13 [ HF_TOKEN = "*************************************"
```

(Table borders removed for print.) Trivy masks the token in its report. In a real project you would now revoke the token at the provider, because it has been in your history.

### Step 4: Scan the SBOM instead of the image

Once you have an SBOM you can re-scan it every day without rebuilding or even having the image. New CVEs appear daily; your SBOM does not change.

```bash
$ docker run --rm -v trivycache:/root/.cache -v "$PWD":/w \
    aquasec/trivy:0.77.0 sbom --severity CRITICAL /w/sbom_image.cdx.json
```

Grype is a second opinion that reads the same file: `docker run --rm -v "$PWD":/w anchore/grype:v0.122.1 sbom:/w/sbom_image.cdx.json`. Using two scanners is common, because their databases differ.

### Step 5: Pin the scanner by digest

Remember the 2026 Trivy incident: tags were moved to point at malicious content. A digest is a hash of the image itself, so it cannot be moved. Find it, save it in a variable and run Trivy by digest:

```bash
$ TRIVY=$(docker image inspect --format '{{index .RepoDigests 0}}' aquasec/trivy:0.77.0)
$ echo "$TRIVY"
$ docker run --rm "$TRIVY" --version
```

`echo` prints a line of the form `aquasec/trivy@sha256:` followed by 64 hexadecimal characters. Write that full line into your scripts and CI files instead of the tag. The last command prints `Version: 0.77.0`.

GitHub Actions can be pinned the same way. This command prints the commit SHA that the `v7` tag of `actions/checkout` points to today:

```bash
$ git ls-remote https://github.com/actions/checkout refs/tags/v7
```

In a workflow you would then write `uses: actions/checkout@<that 40-character SHA> # v7`, keeping the version as a comment for humans.

## Troubleshooting

"TOOMANYREQUESTS" from Docker Hub: wait an hour or use the mirror `mirror.gcr.io/aquasec/trivy:0.77.0`. The first run downloads a database of roughly 140 MB. Grype was not run while testing this book (its database host was not reachable from the test machine), so treat its output as unverified.

## You are done when

You can explain where each finding lives (OS layer, Python package or your own file) and you run your scanner by digest.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.4 Vetting and scanning what you depend on: scanning four layers
- Section 6.7 SBOMs, ML-BOMs, model cards and provenance: using an SBOM for fast impact checks

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
