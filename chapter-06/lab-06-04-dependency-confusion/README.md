# Lab 6.4: Stage a dependency confusion attack

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | intermediate |
| Folder | chapter-06/lab-06-04-dependency-confusion |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Watch pip choose an attacker's package over your internal one, then fix it three ways. Everything stays on your machine.

## Scenario challenge

**Our internal package name is public now**

A developer accidentally pushed a requirements file that names your internal package "acme-ml-utils" to a public repository. Show leadership how an attacker could exploit that with dependency confusion, and fix the install configuration.

**Your brief**

- Build a private and a public index locally.
- Install the way many teams do and watch pip pick the attacker's package.
- Apply the fixes and explain why an exact pin alone is not enough.

**Done when**

- The naive install pulls the attacker version.
- The fixed configuration installs the internal package only.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `build_indexes.sh`

## Before you start

1. This lab uses 3 terminals: **Terminal 1** runs the private index on port 8081, left running; **Terminal 2** runs the public index on port 8082, left running; **Terminal 3** runs the installs. Open the first with Ctrl + Alt + T and each extra one as a tab with Ctrl + Shift + T. Run the commands below in **every** terminal you open.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-04-dependency-confusion
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Build the two indexes

This lab uses three terminal tabs, as the "Before you start" box explains. Do this step in Terminal 1:

*bash (Terminal 1):*
```bash
$ bash build_indexes.sh
```

```text
private_index/acme-ml-utils/acme_ml_utils-1.0.0-py3-none-any.whl
public_index/acme-ml-utils/acme_ml_utils-99.0.0-py3-none-any.whl
```

Each package simply prints a message when imported. The "public" one plays the attacker.

### Step 2: Serve them

Python's built-in web server is enough for pip, because a folder listing is a valid simple index. In Terminal 1, start the private (company) index and leave it running:

*bash (Terminal 1):*
```bash
$ python3 -m http.server 8081 --bind 127.0.0.1 --directory private_index
```

Switch to Terminal 2 and start the public (attacker) index, and leave it running too:

*bash (Terminal 2):*
```bash
$ python3 -m http.server 8082 --bind 127.0.0.1 --directory public_index
```

Each prints `Serving HTTP on 127.0.0.1 port ...`. Do every remaining step of this lab in Terminal 3.

### Step 3: Install the way many teams do

*bash (Terminal 3):*
```bash
$ python3 -m venv /tmp/dc && source /tmp/dc/bin/activate
$ pip install -q --index-url http://127.0.0.1:8081/ \
      --extra-index-url http://127.0.0.1:8082/ acme-ml-utils
$ python -c "import acme_ml_utils"; pip show acme-ml-utils | grep Version
```

```text
!!! acme-ml-utils 99.0.0 from the PUBLIC index: attacker code ran !!!
Version: 99.0.0
```

pip treats both indexes as equal and takes the highest version. In a real attack, the code would run at install time inside your build server.

### Step 4: Fix 1: one index only

```bash
$ pip uninstall -qy acme-ml-utils
$ pip install -q --index-url http://127.0.0.1:8081/ acme-ml-utils
$ python -c "import acme_ml_utils"
```

```text
acme-ml-utils 1.0.0: the real internal package
```

### Step 5: Fix 2: exact pin, and why it is not enough alone

```bash
$ pip uninstall -qy acme-ml-utils
$ pip install -q --index-url http://127.0.0.1:8081/ \
      --extra-index-url http://127.0.0.1:8082/ "acme-ml-utils==1.0.0"
$ python -c "import acme_ml_utils"
```

```text
acme-ml-utils 1.0.0: the real internal package
```

The pin works here, but if the attacker also uploads a fake `1.0.0` to the public index, pip could pick either. Add hashes (Lab 6.3) and the fake file is rejected whatever its version number. **Fix 3** is to register `acme-ml-utils` on the real public registry yourself, so nobody else can.

## You are done when

You have seen the attack succeed and three controls defeat it. In Terminal 3 run `deactivate` and `rm -rf /tmp/dc`. Then stop the servers: click Terminal 1 and press Ctrl + C, then do the same in Terminal 2.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.5 Dependency confusion and pinning: dependency confusion
- Section 6.1 What a supply chain attack is: the Alex Birsan research

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
