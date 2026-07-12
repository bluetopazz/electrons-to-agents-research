# A State-Space Method for Cross-Layer Constraint Propagation

## Research question

Can heterogeneous local models of an AI system be composed into a calibrated representation that predicts when a constraint at one layer becomes a performance, cost, reliability, or quality bottleneck at another layer?

## Representation

Let a bounded system be a directed multigraph:

```math
G = (V, E)
```

Each node is a local model. Each edge is a typed interface channel. A node has hybrid state:

```math
z_i(t) = (x_i(t), q_i(t))
```

where `x_i` is continuous or count-valued operating state and `q_i` is a discrete mode or configuration. Local transitions may also depend on controls `u_i`, incoming interface values `r_i`, workloads `w_i`, and uncertain parameters `theta_i`.

```math
x_i(t+1) = f_i(x_i(t), q_i(t), u_i(t), r_i(t), w_i(t); theta_i)
```

The method does not require every local model to be differentiable. A measured lookup table, simulator, analytical bound, learned surrogate, or discrete scheduler can be admitted if its interface and validity domain are explicit.

## Interface contracts

Every cross-layer edge must declare:

1. Semantic meaning and direction.
2. Units and aggregation window.
3. Valid operating domain.
4. Measurement or estimation procedure.
5. Uncertainty or error bounds.
6. Provenance: measured, simulated, cited, or assumed.
7. Transformation between producer and consumer.

An interface without these fields is not admissible evidence.

## Constraints and bottlenecks

For constraint `g_k(z,u,w;theta) <= b_k`, normalized slack is:

```math
s_k = (b_k - g_k) / max(|b_k|, epsilon)
```

A bottleneck is not merely a slow component. It is an active or near-active constraint whose relaxation changes a declared system objective under the studied workload. This definition separates binding constraints from visually prominent but non-causal metrics.

## Propagation analysis

The method supports four complementary analyses:

- **Local sensitivity:** small changes within one valid regime.
- **Finite intervention:** discrete changes such as kernel or scheduler selection.
- **Path effect:** influence transmitted through a declared graph path.
- **Regime transition:** a switch in the active constraint or discrete operating mode.

Cross-layer causality is claimed only from controlled intervention or a justified identification strategy. Correlation and predictive association are labeled accordingly.

## Timescale discipline

Memory transactions, kernel execution, cache residency, scheduling, and agent jobs operate on different clocks. Local models retain their native timescales. Interfaces define aggregation and synchronization rather than forcing all layers into one global update interval.

## Required baselines

Every bounded case study must compare the structured method with simpler alternatives:

- additive component accounting;
- static critical-path accounting;
- an adjacent-layer predictive model;
- a direct black-box surrogate when sample size permits.

The additional structure is justified only if it improves held-out prediction, intervention ranking, uncertainty calibration, or failure diagnosis.
