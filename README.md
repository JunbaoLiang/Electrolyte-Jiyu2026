# Electrolyte-Jiyu2026

AMOEBA polarizable force-field development and diagnostic tooling for organic
electrolyte solvents.

> **Research status:** active and provisional. The parameter sets produced by the
> current internal workflow are not released here as validated production force
> fields. They were fitted before a correction to the ForceBalance enthalpy-of-
> vaporization estimator and still require corrected-estimator refitting,
> independent validation, and a predeclared acceptance rule.

## Scope

The current solvent set comprises tetrahydrofuran (THF), 1,3-dioxolane (DOL),
ethylene carbonate (EC), propylene carbonate (PC), dimethyl carbonate (DMC),
ethyl methyl carbonate (EMC), and diethyl carbonate (DEC). The broader project is
developing a traceable workflow for multipoles, polarization, bonded terms,
van der Waals parameters, and condensed-phase validation.

This public snapshot focuses on material that can be shared responsibly now:

- canonical small-molecule geometry inputs;
- the reviewed ForceBalance enthalpy-of-vaporization patch;
- a read-only Hessian/SVD diagnostic and its compact numerical outputs;
- the diagnostic checklist that defines the scientific review boundary; and
- explicit status, reproducibility, data, and licensing notes.

Large trajectories, live scheduler state, private coordination records,
third-party parameter databases, and provisional numerical force fields are not
included.

## Repository map

```text
analysis/     Read-only ForceBalance diagnostic code and compact results
docs/         Methodology, reproducibility notes, and diagnostic conclusions
molecules/    Seven canonical optimized small-molecule inputs
parameters/   Release status and parameter-provenance policy
patches/      Reviewed patch against ForceBalance 1.9.6-era liquid.py
third_party/  License notices for redistributed third-party material
```

## Current scientific conclusions

The archived DOL analysis supports four bounded conclusions:

1. The corrected vaporization-enthalpy estimator must use potential-energy
   differences and retain the `+RT - P<V>/N` terms.
2. At 298.15 K with 216 liquid molecules, the finite-box kinetic mismatch is
   `3/2 RT (1 - 1/216) = 3.70122 kJ/mol`; `3/2 RT = 3.71844 kJ/mol`
   is the large-box approximation.
3. The seed Hvap–dimer gradient cosine is approximately `-0.694`, which shows a
   directional conflict only. It does not establish gradient-magnitude or
   optimizer dominance.
4. The archived bulk-data Hessian is poorly identifying for the ten fitted vdW
   variables, and accepted steps frequently project into weak data directions.

See [the diagnostic report](docs/forcebalance-vdw-diagnostic.md) for evidence and
limitations.

## Reproducing the published diagnostic

The compact CSV outputs are tracked in
`analysis/forcebalance-vdw/results/`. Recomputing them requires the archived
ForceBalance `objective.p`, `mvals.txt`, and input files, which are intentionally
not stored in Git because they belong to a much larger internal artifact bundle.
The command interface and required archive layout are documented in the analysis
README. Published files are checksummed in `MANIFEST.sha256`.

## External software

The workflow uses [ForceBalance](https://github.com/leeping/forcebalance),
[Tinker](https://github.com/TinkerTools/tinker), and external quantum-chemistry
software. These packages and their parameter databases are not bundled. Users are
responsible for obtaining them from their official distributions and following
their licenses and site-specific HPC policies.

## Citation

Please cite this repository using `CITATION.cff`. Method-specific citations should
also include the relevant ForceBalance and AMOEBA/Tinker publications; see
[methodology](docs/methodology.md).

## License and reuse

No license has yet been selected for project-authored code or data. Public access
therefore does not grant permission to copy, modify, or redistribute that material.
Third-party components remain under their own terms. See
[data and licensing](docs/data-and-licensing.md) before reuse.

Questions and reproducibility reports are welcome through GitHub Issues.
