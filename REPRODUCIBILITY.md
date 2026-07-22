# Reproducibility and Disclosure Boundary

This repository publishes sanitized aggregate evidence rather than the private
integration workbench. Public claims must reconcile with
[`evidence/case-summary.csv`](evidence/case-summary.csv),
[`EVIDENCE_LEDGER.md`](EVIDENCE_LEDGER.md), and [`CORRECTION.md`](CORRECTION.md).

The aggregate record separates the observed measurement from its current
interpretation, control boundary, and disclosure. Frozen negative results remain
visible instead of being rewritten into later successful experiments.

The archive deliberately excludes:

- product-specific state compilers and commercial workflow definitions;
- private or customer data;
- raw machine paths, host identifiers, credentials, and environment secrets;
- full timing traces and operational infrastructure;
- device code, raw meshes, and solver intermediates.

The public note is not an independently reproducible software package. A reader
can audit claim boundaries and aggregate arithmetic, but cannot rebuild every
private integration experiment from this repository alone.

## Public artifact generation

The Markdown note and stable PDF are generated from one structured source:

```bash
python3 tools/build_public_note.py
cd papers
shasum -a 256 -c SHA256SUMS
```

The build requires ReportLab. It does not import the private workbench.
