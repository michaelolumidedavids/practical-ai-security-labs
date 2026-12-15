# Lab 5.5 answer key

| ID | Threat | Lifecycle stage where it belongs | Expected from a BIML-based library? | Required control |
|---|---|---|---|---|
| C1 | Evasion by probing | Receiving runtime inputs | Yes: adversarial examples at runtime are a core BIML risk. | Rules outside the model, probing alerts, retraining |
| C2 | Label poisoning | Raw data collection / preparation | Yes: data poisoning is a core BIML risk. | Label provenance and review of bulk relabelling |
| C3 | Tampered model in registry | Deploying the trained model | Partly: model integrity risks are covered; signing is an engineering control you may need to add. | Signed models, registry write only from pipeline |
| C4 | Extraction from outputs | Generating model outputs | Yes: output-based extraction and inference risks are covered. | Generic decline codes outside the bank |
| C5 | Fail-open on model failure | Scoring service design | No: it is a failure-mode decision, not a property of an ML component. Add by hand. | Rules-based fallback, never approve-all |
| C6 | Drift erodes accuracy | Performance evaluation / operations | Partly: evaluation risks are covered; production drift monitoring often needs adding. | Drift monitoring with alert thresholds |

The brief deliberately removed controls (no label review, no signing, no drift monitoring, fail-open) so the generated model has real gaps to find.
