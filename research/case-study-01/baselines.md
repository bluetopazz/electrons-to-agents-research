# Baseline Definitions

## B0: Additive ledger

Sum isolated median component or request latencies. This baseline ignores overlap, queueing, state, and dependency structure.

## B1: Static critical path

Apply isolated median request latencies to the known agent DAG and sum the longest path. This captures program structure but ignores shared-state interference and regime changes.

## B2: Adjacent-layer model

Predict request latency from kernel and cache features without scheduler or agent-program state. This tests whether long-range composition adds value beyond a conventional neighboring-layer model.

## B3: Direct surrogate

Fit an end-to-end predictor directly from allowed configuration and workload features. Training and evaluation use complete held-out configurations. This tests whether explicit structure adds value over a black-box model.

## M1: Typed hybrid constraint graph

Compose calibrated local models through declared interfaces, retain discrete cache and scheduling modes, and evaluate the agent DAG with uncertainty propagated to job completion.

## Decision rule

M1 is not preferred merely because it is interpretable. It must improve held-out prediction, intervention ranking, calibrated uncertainty, or failure localization enough to justify additional modeling and instrumentation cost.
