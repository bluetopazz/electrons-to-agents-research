# Related Work and Novelty Boundary

## Existing foundations

The proposed method is built around, not in place of, established systems research:

- **Roofline** connects operational intensity to compute and memory-bandwidth ceilings.
- **MAESTRO, Timeloop, and Accelergy** model mappings, accelerator cost, reuse, and energy.
- **TVM and hardware-software co-design systems** expose interactions between compiler choices and hardware targets.
- **Hybrid systems and Ptolemy** provide foundations for composing heterogeneous dynamics and models of computation.
- **Design Structure Matrices** formalize structural dependencies and change propagation.
- **FlashAttention** establishes the importance of memory I/O in attention execution.
- **vLLM and Sarathi-Serve** expose KV-cache allocation and scheduling as serving-level constraints.
- **Agent-serving research** shows that request-level optimization can miss dependencies within agent programs.

## Proposed boundary

E2A's defensible contribution is narrower than a universal theory of the AI stack:

> A typed hybrid constraint graph for composing calibrated local models across hardware, kernels, serving, and agent programs while retaining interface semantics, uncertainty, and regime boundaries.

The method must still demonstrate predictive value over simpler accounting models.

## Primary references

1. Williams, Waterman, and Patterson. [Roofline: An Insightful Visual Performance Model for Multicore Architectures](https://doi.org/10.1145/1498765.1498785).
2. Kwon et al. [MAESTRO: A Data-Centric Approach to Understand Reuse, Performance, and Hardware Cost of DNN Mappings](https://arxiv.org/abs/1805.02566).
3. Chen et al. [TVM: An Automated End-to-End Optimizing Compiler for Deep Learning](https://www.usenix.org/conference/osdi18/presentation/chen).
4. Dao et al. [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135).
5. Kwon et al. [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180).
6. Agrawal et al. [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://www.usenix.org/conference/osdi24/presentation/agrawal).
7. Ptolemy Project. [System Design, Modeling, and Simulation](https://ptolemy.berkeley.edu/ptolemyII/designdoc.htm).

References are links to primary papers or official project documentation. A manuscript release will include a complete bibliography.
