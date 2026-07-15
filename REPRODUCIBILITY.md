# Reproducibility and Disclosure Boundary

This repository publishes sanitized aggregate evidence rather than the private
integration workbench. Public claims must reconcile exactly with
[`evidence/case-summary.csv`](evidence/case-summary.csv) and
[`EVIDENCE_LEDGER.md`](EVIDENCE_LEDGER.md).

The archive deliberately excludes:

- product-specific state compilers and commercial workflow definitions;
- private or customer data;
- raw machine paths, host identifiers, credentials, and environment secrets;
- full timing traces and operational infrastructure;
- device code, raw meshes, and solver intermediates.

The paper is a research note, not an independently reproduced package. A reader
can audit the public claim boundaries and aggregate arithmetic, but cannot
rebuild every private integration experiment from this repository alone. That
limitation is intentional and must remain visible in any citation or derivative
summary.
