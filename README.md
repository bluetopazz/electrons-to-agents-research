# Electrons to Agents

**A public research archive for cross-layer AI systems methodology.**

Electrons to Agents (E2A) studies how constraints move through AI systems: from physical compute and memory, through kernels and serving infrastructure, into agent programs and end-to-end outcomes.

This repository contains research methods, bounded study designs, interface specifications, and claim standards. It intentionally contains no private implementation platform and no unexecuted result claims.

## First bounded case study

The first study follows one measurable path:

```text
memory hierarchy
-> attention kernel
-> KV-cache state
-> serving scheduler
-> agent program
-> job-completion time
```

The study asks whether a typed, hybrid constraint graph can predict end-to-end job-completion time and regime changes more accurately than additive latency accounting or adjacent-layer models.

**Current status:** protocol ready; empirical execution deferred pending a controlled multi-configuration environment. See [Case Study 01](research/case-study-01/README.md).

## Research position

E2A is not a claim to replace Roofline analysis, accelerator cost models, compiler systems, inference engines, or agent runtimes. It is a proposed composition method for connecting evidence from these layers while preserving units, uncertainty, validity domains, and causal limits.

The central representation is a **typed hybrid constraint graph**:

- Nodes are bounded local models.
- Edges are explicit interface contracts.
- State may be continuous, discrete, observed, latent, or uncertain.
- Constraint propagation is evaluated through interventions and regime changes, not analogy.
- Claims are admitted only when they survive predefined evidence gates.

## Repository map

| Path | Purpose |
| --- | --- |
| [`research/method.md`](research/method.md) | State-space and constraint-graph method |
| [`research/case-study-01/`](research/case-study-01/) | First bounded case-study protocol |
| [`research/related-work.md`](research/related-work.md) | Literature boundary and novelty discipline |
| [`research/claim-policy.md`](research/claim-policy.md) | Evidence, disclosure, and falsification rules |
| [`schemas/`](schemas/) | Machine-readable interface and trace contracts |

## Disclosure

This is an early research program, not a validated systems framework. Planned studies are identified as planned. No benchmark result, causal claim, or hardware generalization should be inferred from the repository's architecture diagrams or protocols.

## Citation

If referencing the archive before a formal paper release, cite the repository and access date. A formal citation file will be added when the first manuscript is released.

## License

Text and diagrams are licensed under [CC BY-NC 4.0](LICENSE). Third-party works remain under their respective licenses.
