# Electrons to Agents

**A public research archive for cross-layer, state-aware AI systems.**

Electrons to Agents (E2A) studies how constraints move from physical compute
and numerical execution into stateful software, governed proposals, and agent
decisions. The program asks whether those layers can be composed without losing
units, uncertainty, provenance, authorization, fallback behavior, or the right
to abstain.

> E2A is a cross-layer research method, not a claim that one representation
> replaces hardware models, runtimes, policy systems, or agent architectures.
> Each layer retains a bounded contract, and system-level claims are admitted
> only when the complete path survives declared evidence gates.

## Read first

- [Public research note](papers/electrons-to-agents.pdf)
- [Research note source](papers/ELECTRONS_TO_AGENTS.md)
- [Canonical claim](CLAIM.md)
- [Evidence ledger](EVIDENCE_LEDGER.md)
- [Limitations](LIMITATIONS.md)
- [Sanitized case-study summary](evidence/case-summary.csv)
- [Research method](research/method.md)
- [Claim policy](research/claim-policy.md)

## Program map

```text
physical and numerical constraints
        -> state-aware execution
        -> authorized operational state
        -> authenticated candidate surfaces
        -> evidence-backed proposal
        -> approval, commit, rollback, or abstention
```

The numerical layer never receives identity, unrestricted evidence, or commit
authority. The governed host retains those responsibilities and may fall back
to an exact electronic path or abstain when a trust or validity gate fails.

## What the evidence currently supports

- A strong conventional stateful control reproduced the declared lifecycle
  capabilities, narrowing the novelty claim to representation and composition.
- In one preregistered Python branch workload, a resident overlay reduced
  median phase latency by 23.5% and peak traced allocation by 8.3%; total RSS
  and implementation complexity did not improve.
- Early simulated sparse-decision studies failed reliability gates. A later
  deterministic boundary certificate reached zero false-safe decisions in the
  tested held-out cohorts while retaining a 3.91% high-resolution access bound.
- A governed software/simulator stack passed its declared semantic, trust,
  fallback, approval, commit, and rollback gates. This is vertical software
  closure, not autonomous action or optical hardware advantage.
- A reflexive controller preserved safety and rollback but lost to its strong
  planning control. A later predictive representation matched the control
  objective within the declared tolerance using fewer exact action evaluations,
  but the held-out cohort is still too small for a broad claim.

## Archive boundary

This repository is the curated public surface. It contains methods, papers,
schemas, claim boundaries, and sanitized aggregate evidence. Product-specific
operational compilers, private datasets, customer workflows, credentials, raw
timing logs, machine paths, and commercial implementation details are excluded.

The public result is a research direction with bounded evidence, not a finished
framework. The strongest open questions are physical-device validation,
independent reproduction, broader workload transfer, stronger conventional
controls, and real operator evaluation.

## Repository map

| Path | Purpose |
| --- | --- |
| [`papers/`](papers/) | Public research note and source |
| [`evidence/`](evidence/) | Sanitized aggregate result ledger |
| [`research/method.md`](research/method.md) | Typed hybrid constraint-graph method |
| [`research/case-study-01/`](research/case-study-01/) | Original bounded protocol |
| [`research/related-work.md`](research/related-work.md) | Literature and novelty boundary |
| [`research/claim-policy.md`](research/claim-policy.md) | Evidence and falsification rules |
| [`schemas/`](schemas/) | Public interface and trace contracts |

## Citation and license

See [CITATION.cff](CITATION.cff). Text, figures, and sanitized evidence are
released under [CC BY-NC 4.0](LICENSE).
