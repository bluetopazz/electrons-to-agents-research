# Electrons to Agents

**A public research archive for governed, state-aware computing.**

Electrons to Agents (E2A) studies how explicit state, evidence, authorization,
numerical execution, and governed decisions can remain connected across a
heterogeneous software stack.

> Explicit state representation does not inherently or uniquely make
> computation faster. Equally capable conventional systems can reproduce the
> same incremental transition work. The supported advantages are conditional:
> exact modeled reuse, compact counterfactual storage, reduced validation or
> materialization overhead, governed transitions, and fallback when locality
> disappears.

## Read first

- [Corrected public research note](papers/electrons-to-agents.pdf)
- [Research note source](papers/ELECTRONS_TO_AGENTS.md)
- [Correction record](CORRECTION.md)
- [Canonical claim](CLAIM.md)
- [Evidence ledger](EVIDENCE_LEDGER.md)
- [Limitations](LIMITATIONS.md)
- [Sanitized case-study summary](evidence/case-summary.csv)
- [Research method](research/method.md)
- [Claim policy](research/claim-policy.md)

## What the evidence supports

- A strong conventional stateful control reproduced all seven declared
  lifecycle capabilities. E2A unifies those capabilities; it does not uniquely
  create them.
- The Case 04 resident overlay measured 23.5% lower median phase latency against
  its original persistent-map control. That bounded measurement remains valid,
  but it is not evidence that state representation inherently causes speed.
- Case 14 preserved modeled semantics and compact branching but performed
  1.2122 times the transition work of a stronger dynamic-slice control.
- Case 15 gave the conventional control equivalent adaptive propagation. E2A
  then matched executed work, inspected fewer nodes, and retained substantially
  fewer branch bytes. Its latency result is secondary and tied to a disclosed
  post-preregistration recovery subset.
- Governed software and simulator studies preserved declared trust, fallback,
  approval, commit, rollback, and abstention boundaries.

## Program map

```text
declared modeled state
        -> complete affected closure or full replay
        -> authorized numerical projection
        -> authenticated candidate surface
        -> evidence-backed proposal
        -> approval, commit, modeled rollback, or abstention
```

The numerical layer never receives unrestricted identity, evidence, or commit
authority. The governed host retains those responsibilities and may use an
exact path or abstain when a semantic, numerical, or trust gate fails.

## Archive boundary

This repository contains methods, papers, schemas, correction records, and
sanitized aggregate evidence. It excludes product-specific operational
compilers, private datasets, customer workflows, credentials, raw timing logs,
machine paths, and commercial implementation details.

The public result is a bounded research program, not a finished framework or a
universal performance claim. Independent reproduction, broader workload
transfer, production security review, and physical-device validation remain
open.

## Citation and license

See [CITATION.cff](CITATION.cff). Text and sanitized evidence are released under
[CC BY-NC 4.0](LICENSE).
