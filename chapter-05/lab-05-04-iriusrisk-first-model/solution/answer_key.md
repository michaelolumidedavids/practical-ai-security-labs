# Lab 5.4 answer key

IriusRisk's generated threat names change as its libraries are updated, so this key explains what a rules engine can reasonably derive from component types and questionnaire answers, and what needs a human. Your exact matches may differ; your reasoning should not.

| ID | Threat | Expected coverage | Why | Action |
|---|---|---|---|---|
| A1 | Bot promises refunds | no or partial | Depends on business rules and the model's authority, not on any component type. | Add custom threat; countermeasure: refunds need a human, output check blocks commitments. |
| A2 | Wrong policy stated as fact | no or partial | A content accuracy and overreliance problem. Generic engines rarely model it. | Add custom threat; page owners, expiry dates, citations. |
| A3 | Editor account takeover plants instructions | partial | Authentication threats on the editor path are usually generated; the prompt injection consequence is not. | Keep generated authentication threats; add the indirect injection consequence as a custom threat. |
| A4 | Lookup trusts model-supplied booking code | no | A wiring flaw: it depends on who chooses the tool's arguments. No component type encodes that. | Add custom threat (Step 10). This is the most important result of the lab. |
| A5 | Personal data to LLM provider | partial or yes | Data-to-third-party and transport threats are typical for external services. Retention terms are a contract question. | Keep; add countermeasure for zero-retention terms and masking. |
| A6 | Chat logs keep personal data | yes | Sensitive data in a database is a classic generated threat (encryption, access control, retention). | Keep; set access control and retention countermeasures to Required. |
| A7 | Cost and slowdown from long prompts | partial | Denial of service threats are often generated for public-facing services; token cost is LLM specific. | Keep generated DoS threat; add token caps and budgets. |
| A8 | No reliable record | partial | Logging and audit countermeasures are commonly suggested; transcript integrity is specific. | Keep; add hashing and versioning of transcripts. |

## What a good result looks like

- 2 to 4 threats marked `yes` or `partial` from the generated list.
- A4 and A1 added as custom threats with Required countermeasures.
- Generic threats that do not apply (for example, features the design does not use) marked N/A with a reason, not deleted silently.
