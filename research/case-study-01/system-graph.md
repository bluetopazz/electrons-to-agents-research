# System Graph

```mermaid
flowchart LR
    H[Memory hierarchy] -->|capacity, bandwidth, traffic| K[Attention kernel]
    K -->|latency, bytes, workspace| C[KV-cache state]
    C -->|resident tokens, blocks, pressure| S[Serving scheduler]
    S -->|queueing, batching, completion events| A[Agent program]
    A -->|arrivals, dependencies, context demand| S
    A --> J[Job-completion time]
    S --> J
```

The feedback edge from the agent program to the scheduler is essential. Agent dependencies, prompt growth, and concurrency alter the workload seen by lower layers; the study is not a one-way ladder.

## Closure

The bounded graph is closed only for declared workload distributions and runtime configurations. External tool latency, network services, model-quality variation, and energy are excluded from the first primary claim unless explicitly measured and introduced as state or disturbance variables.
