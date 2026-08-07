# Methodology Overview

## Scientific objective

The project develops AMOEBA polarizable force fields for seven organic electrolyte
solvents: THF, DOL, EC, PC, DMC, EMC, and DEC. The intended workflow separates
electrostatics, polarization, bonded terms, intermolecular energy data, van der
Waals refinement, and condensed-phase validation so that compensating errors are
visible rather than silently absorbed into one parameter family.

## Workflow layers

1. Curate and optimize molecular structures.
2. Assign multipoles and local frames, then evaluate electrostatic agreement.
3. Define polarization parameters and damping conventions.
4. Assign or fit bonded parameters, with explicit torsion provenance.
5. Build and audit dimer data across attractive, near-minimum, and repulsive
   configurations.
6. Refine selected vdW variables against liquid density, vaporization enthalpy,
   and QM dimer interaction energies.
7. Validate frozen parameters in independent condensed-phase and gas simulations.

The target objective alone is not used to infer optimizer control. The diagnostic
workflow also evaluates target-gradient norms, pairwise gradient cosines,
accepted-step projections, optimizer diagnostics, configuration leverage, and
Hessian identifiability.

## Vaporization enthalpy

The corrected estimator is

```text
Hvap = <Ugas> - <Uliq>/N + RT - P<V>/N
```

with consistent molar units. Potential energies are used for the phase-energy
difference. Total-energy enthalpy remains appropriate for observables such as heat
capacity and thermal expansion.

For a 216-molecule liquid box at 298.15 K, the kinetic difference introduced by
center-of-mass removal is expected to be
`3/2 RT (1 - 1/216) = 3.70122 kJ/mol`. The thermodynamic-limit approximation is
`3/2 RT = 3.71844 kJ/mol = 0.889 kcal/mol`.

## Core references

- L.-P. Wang, T. J. Martinez, and V. S. Pande, “Building Force Fields: An
  Automatic, Systematic, and Reproducible Approach,” *J. Phys. Chem. Lett.* 2014,
  DOI: [10.1021/jz500737m](https://doi.org/10.1021/jz500737m).
- L.-P. Wang, J. Chen, and T. Van Voorhis, “Systematic Parametrization of
  Polarizable Force Fields from Quantum Chemistry Data,” *J. Chem. Theory
  Comput.* 2013, DOI:
  [10.1021/ct300826t](https://doi.org/10.1021/ct300826t).

Additional AMOEBA, Tinker, and quantum-chemistry citations will be pinned alongside
the corresponding released workflow components.
