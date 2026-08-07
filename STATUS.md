# Project Status

Last updated: 2026-08-07

## Overall status

The project is in active method development. The public repository is a curated
reproducibility snapshot, not a release of production-ready force fields.

| Area | Status | Evidence or next requirement |
|---|---|---|
| Seven solvent inputs | Available | Optimized THF, DOL, EC, PC, DMC, EMC, and DEC structures are tracked. |
| ForceBalance Hvap patch | Reviewed | Value and gradient use potential energies; Cp/thermal-expansion total-energy paths and MBAR logic remain unchanged. |
| Archived DOL estimator replay | Partially validated | The old estimator is reproduced and the kinetic mismatch is explained within archived uncertainty; independent same-Hamiltonian validation remains incomplete. |
| DOL gradient analysis | Reviewed | Seed Hvap–dimer directional cosine reproduced; target magnitude and accepted-step projections do not support a dimer-dominance claim. |
| DOL identifiability analysis | Reviewed | The archived Hessian is weakly identifying; accepted steps often enter soft directions. |
| Independent Run A control | In progress internally | No public scientific verdict is claimed until the run and predeclared comparison are complete. |
| Seven numerical force fields | Withheld / provisional | Corrected-estimator refits and independent validation are incomplete; third-party-derived content also requires a release review. |
| Experimental target provenance | Incomplete | Primary-source tables, pressure, method, uncertainty, and transformation rules must be pinned. |
| Unified acceptance rule | Not approved | Thresholds in the diagnostic checklist are examples, not adopted criteria. |

## Interpretation boundary

The public evidence does not establish that the dimer target controls optimizer
steps, that longer trajectories are the primary remedy, or that any current
iteration is scientifically accepted. Those conclusions require target-gradient
magnitudes, accepted-step projections, fixed-parameter validation, and an approved
multi-objective acceptance rule.
