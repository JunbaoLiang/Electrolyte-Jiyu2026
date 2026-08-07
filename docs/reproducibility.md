# Reproducibility

## What this snapshot reproduces

The tracked CSV files preserve the reviewed DOL Hessian eigenvalue summaries,
weakest-mode components at selected iterations, and accepted-step projection
fractions. The Python reader records the exact reconstruction used for those
outputs.

The published repository does not contain the archived ForceBalance objective
pickles, trajectories, optimizer state, or complete parameter files. Those
artifacts are substantially larger and have additional provenance and licensing
requirements. Consequently, the CSV outputs can be inspected and checked for
internal consistency here, but full numerical regeneration requires the private
archive layout described in the analysis README.

## Environment boundary

The original diagnostic used Python, NumPy, ForceBalance 1.9.6-era source, and a
Tinker 9 workflow. The exact MD executable version was not captured in the archived
stdout and remains a provenance gap. No lockfile or container is claimed for this
snapshot.

## Numerical determinism

The Hessian summary is eigenvalue-derived and was byte-stable in the reviewed
environment. Eigenvectors are sign-normalized by their largest-magnitude component,
but nearly degenerate eigenspaces can still vary across LAPACK implementations.
Eigenvector-derived files should therefore be compared numerically (approximately
`1e-15` in the reviewed reruns), not assumed byte-identical on every platform.

## Snapshot integrity

`MANIFEST.sha256` covers every tracked public file except the manifest itself. Run
the following from the repository root:

```bash
sha256sum --check MANIFEST.sha256
```

This verifies the public snapshot only; it is not a checksum manifest for the
private trajectory archive.
