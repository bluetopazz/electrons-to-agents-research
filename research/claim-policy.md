# Claim and Evidence Policy

## Evidence states

Every substantive claim must be labeled internally as one of:

- **Proposed:** a method or hypothesis without empirical validation.
- **Observed:** directly measured under a documented configuration.
- **Estimated:** calculated from measured values and stated assumptions.
- **Simulated:** produced by a declared model with calibration limits.
- **Supported:** survives the preregistered comparison and uncertainty checks.
- **Rejected:** fails a predefined gate.

## Claim gates

A cross-layer result is publishable only when:

1. Every interface value has units, provenance, and a validity domain.
2. Raw measurements are retained or their absence is disclosed.
3. Configuration, workload, software, and hardware state are recorded.
4. Simpler baselines are evaluated on the same held-out conditions.
5. Negative and contradictory results are retained.
6. Uncertainty is propagated or bounded.
7. The claim does not generalize beyond tested devices, models, workloads, or regimes.

## Falsification

The proposed composition method is not justified if it fails to improve at least one declared end-to-end objective over simpler models, or if its improvement disappears under held-out configurations. A null result is a valid output and must not be replaced with architectural narrative.

## Public disclosure boundary

Public artifacts may include protocols, schemas, normalized plots, aggregate measurements, and negative findings. They must not expose credentials, private infrastructure, proprietary datasets, personal traces, live operational state, or third-party restricted data.
