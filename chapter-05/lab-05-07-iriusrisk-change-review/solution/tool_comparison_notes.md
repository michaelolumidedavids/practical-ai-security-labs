# Lab 5.7 notes: comparing IriusRisk and pytm

These notes describe typical results; record what *you* observed.

- **Generic coverage:** IriusRisk usually raises more generic web, data and infrastructure threats with less typing, because its libraries hold many component-specific rules. pytm raises what its rule set encodes; version 1.4.1 includes LLM and agent rules mapped to OWASP LLM entries.
- **AI-specific coverage:** pytm can flag LLM elements directly when you model them as LLM or agent elements. IriusRisk's coverage depends on which AI components and libraries your account offers; generic components bring no AI threats.
- **Wiring flaws:** neither tool reliably infers that a tool trusts arguments chosen by the model, or that a bot can issue vouchers without a server-side check. These came from humans in Labs 5.4 and 5.7.
- **Workflow:** pytm lives in the repository and changes through pull requests. IriusRisk gives countermeasure states, standards and reports that suit governance and audit.
- **Conclusion:** use a tool for breadth and consistency, and a human STRIDE pass with the AI question bank for depth.
