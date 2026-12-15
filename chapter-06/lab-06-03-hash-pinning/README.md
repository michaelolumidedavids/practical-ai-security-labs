# Lab 6.3: Pin dependencies with hashes

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Folder | chapter-06/lab-06-03-hash-pinning |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Turn a loose list of two packages into a fully locked, hash-checked file, then prove that pip refuses a tampered package.

## Scenario challenge

**Make the build refuse a swapped package**

After hearing about poisoned packages on public registries, the platform team wants builds that install exactly the packages that were reviewed, byte for byte, and fail loudly if anything changes.

**Your brief**

- Compile a fully locked requirements file with hashes.
- Install in hash-checking mode.
- Simulate a tampered package and show pip refuses it.

**Done when**

- Installation succeeds with the locked file.
- The tampered package is rejected with a hash mismatch.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `requirements.in`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-03-hash-pinning
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Internet access in the VM. Check: `curl -sI https://pypi.org | head -1` must print a line containing `200`.

## Solution walkthrough

### Step 1: Compile a lock file

```bash
$ cat requirements.in
flask
requests
$ pip-compile --generate-hashes --strip-extras requirements.in
$ grep -E '^[a-z]' requirements.txt
```

```text
blinker==1.9.0 \
certifi==2026.11.20 \
charset-normalizer==3.5.3 \
click==8.5.1 \
flask==3.1.3 \
idna==3.21 \
itsdangerous==2.2.0 \
jinja2==3.1.6 \
markupsafe==3.0.4 \
requests==2.34.2 \
urllib3==2.8.0 \
werkzeug==3.1.9 \
```

Two direct dependencies became twelve exact pins and 343 `sha256` hashes (one per published file: each wheel for each platform, plus the source archive). Your versions will be newer if you run this later; that is expected.

### Step 2: Install in hash-checking mode

```bash
$ python3 -m venv /tmp/pinned && source /tmp/pinned/bin/activate
$ pip install --require-hashes -r requirements.txt
```

It installs normally. With `--require-hashes`, every package, including indirect ones, must have a matching hash, or nothing is installed.

### Step 3: Simulate a tampered package

Make a copy of the lock file, `/tmp/bad.txt`, in which the first character of **both** hashes under `flask==` is changed. (pip accepts any listed hash, so changing only one is not enough.) This snippet does it for you:

```bash
$ python3 - <<'EOF'
import re
t = open("requirements.txt").read()
s = t.index("flask=="); e = t.index("\n", t.index("# via", s))
blk = re.sub(r"sha256:([0-9a-f])", lambda m: "sha256:" + ("0" if m.group(1) != "0" else "1"), t[s:e])
open("/tmp/bad.txt", "w").write(t[:s] + blk + t[e:])
EOF
$ diff requirements.txt /tmp/bad.txt
```

```text
194,195c194,195
<     --hash=sha256:0ef0e52b8a9cd932855379197dd8f94047b359ca0a78695144304cb45f87c9eb \
<     --hash=sha256:f4bcbefc124291925f1a26446da31a5178f9483862233b23c0c96a20701f670c
---
>     --hash=sha256:1ef0e52b8a9cd932855379197dd8f94047b359ca0a78695144304cb45f87c9eb \
>     --hash=sha256:04bcbefc124291925f1a26446da31a5178f9483862233b23c0c96a20701f670c
```

Only the first character of each of the two Flask hashes differs. (Line numbers depend on your versions.) Now remove Flask and reinstall it from the tampered file:

```bash
$ pip uninstall -y flask && pip install --require-hashes -r /tmp/bad.txt
```

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE.
If you have updated the package versions, please update the hashes. Otherwise,
examine the package contents carefully; someone may have tampered with them.
    flask==3.1.3 from https://files.pythonhosted.org/.../flask-3.1.3-py3-none-any.whl:
        Expected sha256 04bcbefc1242...
        Expected     or 1ef0e52b8a9c...
             Got        f4bcbefc1242...
```

The downloaded file does not match what you approved, so pip stops. This is exactly what you want if a registry, mirror or proxy ever serves a modified package.

## You are done when

Your lock file pins every package and every file hash, and you have seen pip refuse a mismatch. Run `deactivate` and `rm -rf /tmp/pinned` to clean up.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.5 Dependency confusion and pinning: dependency pinning
- Section 6.1 What a supply chain attack is: supply chain attack patterns

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
