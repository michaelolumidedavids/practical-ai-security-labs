# Lab 6.6: Sign and verify a model

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | intermediate |
| Tools | model-signing 1.1.1, OpenSSL |
| Folder | chapter-06/lab-06-06-model-signing |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Sign the exported model folder with your own key, verify it, then tamper with one file and watch verification fail.

## Scenario challenge

**Prove the model we ship is the model we built**

A customer asks how they can verify that the model they downloaded is exactly the one you released. Sign the model folder and show both a passing and a failing verification.

**Your brief**

- Create a signing key pair.
- Sign the model folder and verify it.
- Tamper with one file and show verification fails.

**Done when**

- Verification passes on the original folder.
- Verification fails after tampering, and you can explain why.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab6_5_export_model.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-06-model-signing
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Export the model you will sign

This folder has its own copy of the Lab 6.5 export script. Run it to create the data-only model folder `spam-filter-v1/`:

```bash
$ python lab6_5_export_model.py
$ ls spam-filter-v1
```

```text
Wrote ['config.json', 'model.safetensors']
'win a free prize now': exported=spam original=spam
'agenda for the team meeting': exported=ham original=ham
config.json  model.safetensors
```

### Step 2: Create a signing key pair

```bash
$ openssl ecparam -name prime256v1 -genkey -noout -out signing_key.pem
$ openssl ec -in signing_key.pem -pubout -out signing_key.pub
```

The private key (`.pem`) signs and must be protected. The public key (`.pub`) is shared with anyone who needs to check the model. In production you would keep the private key in a key vault or use Sigstore's keyless signing tied to your CI identity.

### Step 3: Sign the folder

```bash
$ model_signing sign key --private_key signing_key.pem \
      --signature spam-filter-v1.sig spam-filter-v1
```

```text
Signing succeeded
```

### Step 4: Verify it

```bash
$ model_signing verify key --public_key signing_key.pub \
      --signature spam-filter-v1.sig spam-filter-v1
```

```text
Verification succeeded
```

### Step 5: Tamper and verify again

An attacker who swaps the labels would make the filter call every spam message "ham". Make a backup, change the file, and verify:

```bash
$ cp spam-filter-v1/config.json /tmp/config.bak
$ sed -i 's/"ham"/"spam"/' spam-filter-v1/config.json
$ model_signing verify key --public_key signing_key.pub \
      --signature spam-filter-v1.sig spam-filter-v1
```

```text
Verification failed with error: Signature mismatch: ["Hash mismatch for
'config.json': Expected 'Digest(algorithm='sha256', ...)', Actual 'Digest(...)'"]
```

Restore it with `cp /tmp/config.bak spam-filter-v1/config.json` and verification succeeds again.

### Step 6: Look inside the signature

```bash
$ jq -r '.dsseEnvelope.payloadType' spam-filter-v1.sig
$ jq -r '.dsseEnvelope.payload' spam-filter-v1.sig | base64 -d | jq '{_type, predicateType, files: [.predicate.resources[] | {name, digest}]}'
```

```text
application/vnd.in-toto+json
{
  "_type": "https://in-toto.io/Statement/v1",
  "predicateType": "https://model_signing/signature/v1.0",
  "files": [
    { "name": "config.json",       "digest": "fbf4f0a5b175..." },
    { "name": "model.safetensors", "digest": "25f5f2b8a7ae..." }
  ]
}
```

The signature file is a Sigstore bundle. Inside is an **in-toto statement** listing every file with its SHA-256 hash, wrapped in a signed envelope (DSSE). That is provenance and integrity in one small file you ship next to the model.

## Troubleshooting

"No module named OpenSSL": run `pip install pyopenssl==26.5.1` (it is in `requirements-lab.txt`). Never commit `signing_key.pem` to Git.

## You are done when

You can sign a model, verify it, and show that a one-word change in any file is detected.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.7 SBOMs, ML-BOMs, model cards and provenance: provenance and signing
- Section 7.5 Model provenance: model provenance

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
