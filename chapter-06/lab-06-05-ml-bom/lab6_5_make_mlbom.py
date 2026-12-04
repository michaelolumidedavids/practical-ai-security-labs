"""Lab 6.5 step 2: write an ML-BOM (CycloneDX 1.6) with a model card inside.

An ML-BOM is an ingredients list for a model: which files, which data,
which libraries, who made it, what it is for and what it must not be used for.
"""
import hashlib
import json
import pathlib
import uuid
from datetime import datetime, timezone

from cyclonedx.schema import SchemaVersion
from cyclonedx.validation.json import JsonStrictValidator

MODEL_DIR = pathlib.Path("spam-filter-v1")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


files = sorted(p for p in MODEL_DIR.iterdir() if p.is_file())
dataset_file = pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"

bom = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.6",
    "serialNumber": f"urn:uuid:{uuid.uuid4()}",
    "version": 1,
    "metadata": {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "component": {"type": "machine-learning-model", "bom-ref": "model-spam-filter",
                      "name": "spam-filter", "version": "1.0.0"},
    },
    "components": [
        {
            "type": "machine-learning-model",
            "bom-ref": "model-spam-filter-files",
            "name": "spam-filter",
            "version": "1.0.0",
            "description": "Multinomial Naive Bayes spam classifier from Lab 1.1",
            "hashes": [{"alg": "SHA-256", "content": sha256(f)} for f in files],
            "properties": [{"name": "file", "value": f.name} for f in files],
            "modelCard": {
                "modelParameters": {
                    "task": "text-classification",
                    "architectureFamily": "naive-bayes",
                    "modelArchitecture": "MultinomialNB on word counts",
                    "datasets": [{"ref": "data-lab1-messages"}],
                    "inputs": [{"format": "text"}],
                    "outputs": [{"format": "label: spam or ham"}],
                },
                "quantitativeAnalysis": {
                    "performanceMetrics": [{"type": "accuracy", "value": "0.67",
                                            "slice": "6 held-out messages"}]
                },
                "considerations": {
                    "users": ["Lab students"],
                    "useCases": ["Teaching how spam filters work"],
                    "technicalLimitations": ["Trained on only 24 messages",
                                             "Easy to evade by padding with ham words (Lab 1.5)"],
                    "ethicalConsiderations": [{"name": "Do not use on real mail",
                                               "mitigationStrategy": "Lab use only"}],
                },
            },
        },
        {
            "type": "data",
            "bom-ref": "data-lab1-messages",
            "name": "lab1-messages",
            "data": [{"type": "dataset", "name": "24 labelled example messages",
                      "classification": "public",
                      "contents": {"url": dataset_file.as_uri()}}],
        },
        {"type": "library", "bom-ref": "lib-sklearn", "name": "scikit-learn",
         "version": "1.9.1", "purl": "pkg:pypi/scikit-learn@1.9.1"},
        {"type": "library", "bom-ref": "lib-safetensors", "name": "safetensors",
         "version": "0.8.0", "purl": "pkg:pypi/safetensors@0.8.0"},
    ],
    "dependencies": [
        {"ref": "model-spam-filter",
         "dependsOn": ["model-spam-filter-files", "data-lab1-messages",
                       "lib-sklearn", "lib-safetensors"]},
    ],
}

text = json.dumps(bom, indent=2)
error = JsonStrictValidator(SchemaVersion.V1_6).validate_str(text)
if error:
    raise SystemExit(f"ML-BOM is NOT valid CycloneDX 1.6: {error}")
pathlib.Path("spam-filter.mlbom.cdx.json").write_text(text)
print("Valid CycloneDX 1.6 ML-BOM written to spam-filter.mlbom.cdx.json")
for f in files:
    print(f"  {f.name:20s} sha256={sha256(f)[:16]}...")
