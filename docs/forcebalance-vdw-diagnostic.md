# ForceBalance vdW Diagnostic: Reviewed DOL Findings

## Scope

This report summarizes a read-only analysis of an archived DOL ForceBalance vdW
refinement. It distinguishes estimator validation, gradient direction, gradient
magnitude, accepted optimizer motion, and parameter identifiability. No target
weight, parameter, torsion, production source, trajectory, or scheduler state was
changed by the diagnostic.

## Established and reproduced findings

### Estimator boundary

The patch changes the vaporization-enthalpy value and gradient to use liquid and
gas potential energies. The total-energy enthalpy paths needed by heat-capacity and
thermal-expansion properties remain intact, and no MBAR logic was changed.

Stored kinetic-energy data for all 21 archived iterations were compared directly.
The observed liquid-per-molecule minus gas kinetic differences ranged from
3.308 to 3.996 kJ/mol. Every iteration included the finite-box expectation
`3.70122 kJ/mol` within one autocorrelation-aware standard error. The old
approximately `3/2 RT` bias is therefore explained at the resolution of the stored
trajectories, although the archived iterations are correlated and cannot establish
or exclude a small common offset.

### Archived target settings

The archived reconstruction used `normalize_weights=no`, liquid property weights
`w_rho=271.8` and `w_hvap=1.0`, dimer target-level weight `2.2779e-3`, and additive
L2 penalty `0.05`. These values belong specifically to the archived run and must not
be mixed with later run settings.

### Gradient direction and magnitude

At the seed, the weighted density, Hvap, and dimer gradient norms were 8.261,
0.2166, and 0.04164, respectively. The Hvap–dimer objective-gradient cosine was
approximately `-0.694`. The cosine is scale-invariant and indicates directional
opposition only.

For the accepted seed step, target-only predicted projections were approximately
93.7% density, 6.4% Hvap, and -0.08% dimer by signed
`g_target dot delta_theta`. The dimer direction was nearly orthogonal to that step.
The archived evidence therefore does not support the claim that dimer magnitude
dominated the seed step.

### Identifiability

The liquid data block has rank two for ten active vdW variables. Adding the dimer
block makes the persisted data Hessian numerically full rank, but the combined
condition number spans approximately `8.54e3` to `2.20e5` across the archive.
Including the isotropic L2 prior reduces that range to approximately 69 to 2830.

Across 20 accepted steps, the fraction of squared step norm in the eight softest
data-Hessian directions ranged from 5.3% to 99.8%, with median 44.8%; 8 of 20 steps
exceeded 50%. This directly establishes weak parameter identifiability as a material
source of optimizer sensitivity.

## Corrections and limitations

- An earlier narrative called the DOL torsions “zeroed.” Inspection of the actual
  parameter records found seven nonzero borrowed torsion terms. The correct statement
  is that no fitted DOL ring-torsion result was established; zero torsions are not a
  supported DOL confounder.
- Per-configuration dimer gradient derivatives were not archived, so configuration-
  level gradient leverage cannot be reconstructed without a new controlled
  evaluation.
- Independent fixed-parameter validation is incomplete, and no checklist example
  threshold has been adopted as a project acceptance criterion.
- The exact Tinker executable version was not recorded in the archived stdout.

## Current decision boundary

The smallest scientifically motivated decision is whether to design a reduced,
tied, or partially frozen vdW parameter model in response to weak identifiability.
That design and any subsequent simulation are state-changing work and require a
separate approved experiment. Dimer reweighting is not justified from objective
share or the seed directional cosine alone.
