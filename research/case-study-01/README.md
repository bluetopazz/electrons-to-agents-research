# Case Study 01: Memory to Agent Job-Completion Time

**Status:** Protocol ready; execution deferred.

## Bounded path

```text
memory hierarchy
-> attention kernel
-> KV-cache state
-> serving scheduler
-> agent program
-> job-completion time
```

This study is intentionally narrower than the full Electrons to Agents atlas. It asks whether lower-layer memory and execution conditions can be composed with cache, scheduling, and program dependencies to predict an agent job's completion time.

## Primary question

Can a typed hybrid constraint graph predict held-out job-completion time and active-regime changes more accurately than additive latency accounting, static critical-path accounting, or an adjacent-layer model?

## Units of analysis

| Layer | State of interest | Candidate intervention | Output interface |
| --- | --- | --- | --- |
| Memory hierarchy | Capacity, bandwidth, traffic, residency | Memory configuration or pressure | Effective traffic and service time |
| Attention kernel | Prompt/decode shape, I/O demand, mode | Kernel implementation | Latency, bytes moved, workspace |
| KV cache | Resident tokens, fragmentation, allocation state | Allocation policy or context pressure | Available blocks and eviction/allocation events |
| Serving scheduler | Queue, batch composition, prefill/decode mix | Scheduling policy | Start time, completion time, interference |
| Agent program | Call DAG, dependencies, tool waits | Program structure or concurrency | Critical path and job completion |

## Workloads

The initial study uses two bounded synthetic agent programs:

1. **Linear:** three dependent model calls.
2. **Fork-join:** two independent calls followed by one dependent synthesis call.

Prompt length, generated length, arrival pattern, concurrency, and context state are controlled. Synthetic prompts avoid private-data leakage and make repetitions comparable.

## Experimental factors

- At least two memory or accelerator configurations.
- At least two attention execution modes where the runtime permits controlled selection.
- Multiple context-length and KV-pressure levels.
- Sequential and contention-bearing scheduler conditions.
- Linear and fork-join agent graphs.
- Repeated runs with warm-up and randomized condition order.

A single laptop/runtime pilot may test instrumentation, but it cannot support the main cross-configuration claim.

## Outcomes

Primary outcome:

```text
agent job-completion time = terminal completion - initial admission
```

Secondary outcomes include time to first token, inter-token latency, queue delay, prompt processing time, cache occupancy, allocation failures, throughput, and prediction interval coverage.

## Comparison models

- Additive sum of isolated component medians.
- Static DAG critical path using isolated request medians.
- Adjacent-layer model terminating at request or serving behavior.
- Direct black-box surrogate over configuration features.
- Proposed typed hybrid constraint graph.

## Hypotheses

**H1.** The structured graph lowers held-out job-completion-time error relative to additive and static critical-path accounting.

**H2.** Explicit discrete state improves prediction around cache-pressure and scheduling regime changes.

**H3.** The graph ranks end-to-end interventions more reliably than local latency rankings.

**H4.** Prediction intervals achieve declared coverage on held-out configurations.

**H5.** Any accuracy gain is large enough to justify the method's added complexity.

## Execution gate

The study remains deferred until the environment provides:

- controlled kernel and scheduler observability;
- more than one meaningful hardware or memory condition;
- synchronized request, cache, scheduler, and agent traces;
- sufficient repeated runs for held-out evaluation;
- a stable mechanism for recording software and firmware configuration.

No result should be inferred from this protocol.

## Study artifacts

- [Measurement protocol](measurement-protocol.md)
- [Baseline definitions](baselines.md)
- [System graph](system-graph.md)
- [Interface schema](../../schemas/interface-contract.schema.json)
- [Trace schema](../../schemas/trace-record.schema.json)
