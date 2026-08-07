# ForceBalance AMOEBA vdW Refinement — Integrated Diagnostic Checklist

## Objective

Diagnose and stabilize an AMOEBA vdW refinement using the following targets:

- Liquid density
- Enthalpy of vaporization, ΔH_vap
- QM dimer interaction energies

The known ForceBalance ΔH_vap estimator bias has already been patched. Do not assume that the remaining ΔH_vap oscillation is caused by the same estimator issue.

Do not modify weights, parameters, trajectories, or production files until the corresponding diagnostic section has been completed and documented.

---

## 0. Preserve provenance

- [ ] Record the ForceBalance commit/version.
- [ ] Record the exact Python environment and imported `forcebalance` path.
- [ ] Record the MD engine version and executable path.
- [ ] Record the force-field file checksum for every iteration being analyzed.
- [ ] Preserve the original unpatched ForceBalance source.
- [ ] Preserve the patched source and exact diff.
- [ ] Confirm that the running job imports the patched file rather than another installation.
- [ ] Archive the full input, output, optimizer state, target files, and trajectories.
- [ ] Do not alter the active run while diagnosing it.

Required output:

```text
ForceBalance version:
ForceBalance import path:
MD engine/version:
Original source backup:
Patch diff:
Running job uses patched source: YES/NO
```

---

## 1. Verify the ΔH_vap estimator patch

The corrected estimator should use potential energies for the phase-energy difference:

\[
\Delta H_{\mathrm{vap}}
=
\langle U_{\mathrm{gas}}\rangle
-
\frac{\langle U_{\mathrm{liq}}\rangle}{N_{\mathrm{mol}}}
+
RT
-
\frac{P\langle V\rangle}{N_{\mathrm{mol}}}
\]

where all quantities must use consistent molar units.

- [ ] Confirm that `U_gas` and `U_liq` are potential energies only.
- [ ] Confirm that gas and liquid kinetic energies are excluded from the ΔH_vap value.
- [ ] Confirm that potential-energy derivatives are used for the ΔH_vap gradient.
- [ ] Confirm that total energy/enthalpy remains available for Cp, thermal expansion, and other targets that require it.
- [ ] Confirm that the MBAR/reweighting implementation was not unintentionally changed.
- [ ] Confirm that the pressure-volume term has the correct sign: `−P<V>/Nmol`.
- [ ] Confirm that the ideal-gas correction is `+RT`.
- [ ] Confirm whether `P<V>` is calculated from instantaneous or averaged volume, and reproduce the ForceBalance convention exactly.
- [ ] Confirm all energy units before comparing values.

Important unit check:

```text
At 298.15 K:
3/2 RT = 3.718 kJ/mol = 0.889 kcal/mol
```

Do not report this as 3.7 kcal/mol.

---

## 2. Reproduce the old and corrected estimators from stored trajectories

For at least three iterations—seed, a good intermediate iteration, and a bad late iteration—calculate:

- [ ] ForceBalance-reported ΔH_vap.
- [ ] Independently replayed old total-energy estimator.
- [ ] Independently replayed potential-only estimator.
- [ ] Independent validation result.
- [ ] Difference between old and corrected estimators.
- [ ] Theoretical `3/2 RT` kinetic-DOF contribution.
- [ ] The small `P<V>/Nmol` correction.

Required table:

| Iteration | FB reported | Old replay | Potential-only replay | Independent validation | Old→new shift | 3/2 RT |
|---|---:|---:|---:|---:|---:|---:|

Pass criteria:

- Old replay reproduces the archived ForceBalance result within numerical precision.
- Corrected replay agrees with independent validation within sampling uncertainty.
- The old-to-new shift is consistent with the kinetic-DOF mismatch.
- No unexplained constant offset remains.

---

## 3. Confirm that gas and liquid simulations represent the same Hamiltonian

- [ ] Same molecular parameters in both phases.
- [ ] Same bonded terms.
- [ ] Same multipoles and polarization parameters.
- [ ] Same vdW parameters.
- [ ] Same polarization convergence threshold.
- [ ] Same intramolecular exclusions and scaling rules.
- [ ] Same molecular geometry conventions.
- [ ] No accidental parameter-file mismatch between optimization and validation.
- [ ] No hidden restraints in one phase only.
- [ ] No inconsistent treatment of constraints.
- [ ] Correct molecule count in the liquid box.
- [ ] Gas calculation contains exactly one molecule.
- [ ] COM removal settings are documented for both phases.
- [ ] The potential-only formula is insensitive to the kinetic DOF mismatch.

For AMOEBA:

- [ ] Keep `self_pol_mu0 = 0` and `self_pol_alpha = 0` unless a separately justified correction is required.
- [ ] Do not add a self-polarization correction merely because it is used by some fixed-charge workflows.
- [ ] Confirm that explicit induced dipoles are active in both phases.

---

## 4. Verify ForceBalance target settings

Record, do not infer, the effective settings:

```text
density denominator:
Hvap denominator:
density target weight:
Hvap target weight:
dimer target weight:
target-level weight:
normalize_weights:
hvap_subaverage:
number of temperatures:
number of pressures:
number of dimer configurations:
dimer objective uses SUM or MEAN:
regularization strength:
```

- [ ] Confirm `hvap_denom` has the intended physical scale.
- [ ] Confirm the density and ΔH_vap residuals are fractional or absolute as intended.
- [ ] Confirm whether target weights are applied before or after denominators.
- [ ] Confirm whether the dimer objective is a sum over configurations or a per-configuration mean.
- [ ] Confirm whether increasing the number of dimer configurations automatically increases its objective.
- [ ] Confirm no target weight is being applied twice.
- [ ] Confirm `normalize_weights` behavior from the source, not only from documentation.
- [ ] For a single-temperature target, confirm whether MBAR weights are uniform.
- [ ] Confirm inactive options such as `cvib_intra`, `cvib_inter`, and `cni`.

Important interpretation:

A dimer target contributing 75% of the objective does not, by itself, prove that it drives the optimizer. Parameter steps are controlled by gradients and the approximate Hessian.

---

## 5. Decompose the objective by target and iteration

For every iteration, report:

- Density value, residual, normalized residual, and objective contribution.
- ΔH_vap value, residual, normalized residual, and objective contribution.
- Dimer RMSE, weighted RMSE, and objective contribution.
- Regularization contribution.
- Total objective.
- Statistical uncertainty for each bulk property.
- Parameter displacement from the previous iteration.

Required table:

| Iter | ρ error % | Hvap error % | Dimer RMSE | Xρ | XHvap | Xdimer | Xreg | Total X | ‖Δθ‖ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|

- [ ] Distinguish objective changes caused by parameter motion from changes caused by sampling noise.
- [ ] Do not interpret an increasing objective fraction as an increasing numerical weight.
- [ ] Identify the exact iteration at which ΔH_vap begins moving away from experiment.
- [ ] Identify which parameters moved immediately before that change.

---

## 6. Determine which target actually drives each parameter step

Extract the per-target gradients:

\[
\mathbf g_\rho,\qquad
\mathbf g_H,\qquad
\mathbf g_{\mathrm{dimer}},\qquad
\mathbf g_{\mathrm{reg}}
\]

For every iteration, calculate:

- [ ] Gradient norm for each target.
- [ ] Gradient contribution after all target weights and denominators.
- [ ] Pairwise cosine similarity between target gradients.
- [ ] Projection of the accepted parameter step onto each target gradient.

Use:

\[
\cos(\mathbf g_i,\mathbf g_j)
=
\frac{\mathbf g_i\cdot\mathbf g_j}
{\|\mathbf g_i\|\|\mathbf g_j\|}
\]

and

\[
\Delta X_i^{\mathrm{pred}}
\approx
\mathbf g_i\cdot\Delta\boldsymbol{\theta}
\]

Required table:

| Iter | ‖gρ‖ | ‖gHvap‖ | ‖gdimer‖ | cos(Hvap,dimer) | gρ·Δθ | gHvap·Δθ | gdimer·Δθ |
|---:|---:|---:|---:|---:|---:|---:|---:|

Interpretation:

- `cos(Hvap,dimer) ≈ −1`: strong target conflict.
- `cos(Hvap,dimer) ≈ 0`: targets control different parameter directions.
- `cos(Hvap,dimer) ≈ +1`: targets should improve together; investigate optimizer or gradient noise if they do not.
- A large objective contribution with a small gradient may not control the step.
- A small objective contribution with a large gradient may strongly control the step.

Do not conclude that the dimer target is driving the fit until this analysis is complete.

---

## 7. Audit the dimer dataset and its normalization

For every dimer configuration, report:

- QM interaction energy.
- MM interaction energy.
- Residual.
- Statistical/assigned weight.
- Contribution to the dimer objective.
- Contribution to the dimer gradient norm.
- Minimum intermolecular distance.
- Dimer orientation/category.
- Attractive, near-minimum, or repulsive classification.

Required outputs:

- [ ] Residual versus QM interaction energy plot.
- [ ] Residual versus minimum intermolecular distance plot.
- [ ] Per-configuration objective contribution plot.
- [ ] Per-configuration gradient-leverage plot.
- [ ] List of the top ten configurations controlling the objective.
- [ ] List of the top ten configurations controlling the gradient.

Check specifically:

- [ ] Whether a small number of high-energy repulsive structures dominates the fit.
- [ ] Whether duplicated or highly correlated configurations are present.
- [ ] Whether the dataset adequately samples attractive wells and equilibrium contacts.
- [ ] Whether configuration weights are physically justified.
- [ ] Whether the interaction energies are counterpoise corrected where appropriate.
- [ ] Whether QM and MM use identical geometries.
- [ ] Whether monomer deformation energy is included or excluded consistently.
- [ ] Whether total interaction energy or only intermolecular interaction energy is being fitted.
- [ ] Whether the dimer target is a sum or an average over 50 configurations.

Preferred normalization:

\[
X_{\mathrm{dimer}}
=
\left(
\frac{\mathrm{RMSE}_{\mathrm{dimer}}}
{\tau_{\mathrm{dimer}}}
\right)^2
\]

The target should not become stronger merely because more configurations were added.

If needed, divide the dataset into:

- Attractive configurations
- Near-minimum configurations
- Moderately repulsive configurations

Normalize each group separately so that numerous repulsive points cannot overwhelm the physically relevant attractive region.

---

## 8. Determine whether vdW is compensating for errors in other energy components

The total dimer residual may contain errors from:

\[
\Delta E_{\mathrm{total}}
=
\Delta E_{\mathrm{electrostatics}}
+
\Delta E_{\mathrm{polarization}}
+
\Delta E_{\mathrm{vdW}}
+
\Delta E_{\mathrm{other}}
\]

- [ ] Determine how multipoles were generated.
- [ ] Confirm local-frame definitions and multipole assignment.
- [ ] Check polarization parameters and damping conventions.
- [ ] Compare QM and AMOEBA electrostatic potentials where possible.
- [ ] Use SAPT or another energy-decomposition analysis if available.
- [ ] Determine whether the dimer residual is actually a vdW residual.
- [ ] Check whether varying vdW is compensating for fixed electrostatic or polarization errors.
- [ ] Inspect attractive and repulsive regions separately.

Red flag:

If total dimer energy is fitted using only vdW parameters, ForceBalance may create compensating vdW parameters that reproduce gas-phase dimers but damage liquid cohesive energy and ΔH_vap.

---

## 9. Check optimizer behavior and gradient reliability

For every iteration, extract:

- [ ] Trust radius.
- [ ] Proposed step norm.
- [ ] Accepted step norm.
- [ ] Step quality.
- [ ] Predicted objective change.
- [ ] Actual objective change.
- [ ] Whether the step was accepted or rejected.
- [ ] Hessian condition estimate if available.
- [ ] Parameters at or near bounds.

Investigate:

- [ ] Whether ΔH_vap excursions follow unusually large parameter steps.
- [ ] Whether poor step-quality values coincide with bad iterations.
- [ ] Whether predicted and actual target changes have the same sign.
- [ ] Whether the trust radius expands despite poor prediction.
- [ ] Whether one epsilon or radius parameter repeatedly hits a boundary.

Perform finite-difference checks on the most influential parameters:

- [ ] Select at least one vdW radius parameter.
- [ ] Select at least one epsilon parameter.
- [ ] Recompute central finite differences using controlled perturbations.
- [ ] Compare numerical gradients with the gradients used by ForceBalance.
- [ ] Repeat with a second trajectory or random seed if practical.
- [ ] Report gradient sign, magnitude, and uncertainty.

A property uncertainty smaller than iteration-to-iteration movement proves that parameters are moving, but it does not prove that the parameter gradients are noise-free.

---

## 10. Separate sampling uncertainty from parameter movement

At fixed parameters, repeat the property evaluation using independent seeds for:

- A good iteration, such as iteration 7 or 10.
- A bad late iteration, such as iteration 14 or 15.
- The seed parameters.

For each fixed parameter set:

- [ ] Run at least two independent liquid simulations.
- [ ] Run independent gas simulations if the gas contribution is non-negligible.
- [ ] Calculate equilibration time.
- [ ] Calculate autocorrelation times.
- [ ] Calculate effective sample sizes.
- [ ] Compare block-average and replicate uncertainties.
- [ ] Compare the independent mean with the ForceBalance reported value.

Required table:

| Parameter set | Replicate | Density | Hvap | Dimer RMSE | Effective samples |
|---|---:|---:|---:|---:|---:|

Interpretation:

- Replicates agree but iterations differ: parameter-step problem.
- Replicates disagree strongly: sampling/convergence problem.
- Gradient signs change between replicates: gradient-noise problem.

Do not increase trajectory length automatically unless these tests demonstrate inadequate effective sampling.

---

## 11. Check parameter identifiability

Density, ΔH_vap, and dimer energy may constrain overlapping combinations of vdW radius and epsilon rather than unique parameters.

- [ ] Calculate or extract the approximate Hessian.
- [ ] Perform eigenvalue or SVD analysis.
- [ ] Identify near-null parameter combinations.
- [ ] Calculate parameter correlations.
- [ ] Determine which atom classes are weakly represented in the dimer dataset.
- [ ] Determine which parameters are constrained almost entirely by one target.
- [ ] Check whether multiple atom classes are attempting to describe the same chemical environment.
- [ ] Check whether radius and epsilon are strongly anticorrelated.
- [ ] Review prior/regularization strength.

Possible responses to poor identifiability:

- Tie chemically equivalent parameters.
- Fit fewer parameters.
- Add physically relevant dimer orientations.
- Add additional temperatures or state points.
- Strengthen reasonable priors.
- Freeze insensitive parameters.

Do not solve identifiability by allowing unconstrained torsions or vdW parameters to absorb arbitrary residuals.

---

## 12. Audit torsion–vdW coupling

Do not perform bulk vdW fitting with chemically important torsions zeroed.

Zero torsions can alter:

- Gas-phase conformer populations.
- Liquid conformer populations.
- Intramolecular contacts.
- Molecular shape and packing.
- Accessible intermolecular contact geometries.
- Average potential energies in both phases.
- The resulting density and ΔH_vap gradients.

Check:

- [ ] Were any fitted torsions zero during the current vdW refinement?
- [ ] Were reasonable analog torsions present?
- [ ] Are gas and liquid conformer distributions physically plausible?
- [ ] Does the molecule remain in the intended conformational basin?
- [ ] Do fitted vdW parameters compensate for missing torsional barriers?
- [ ] Does the dimer dataset represent conformers populated in the liquid?

Preferred workflow:

1. Assign physically reasonable analog torsions.
2. Perform an initial QM torsion fit.
3. Refine vdW using nonzero provisional torsions.
4. Refit torsions using the updated nonbonded parameters.
5. Re-evaluate bulk properties.
6. If necessary, perform one additional vdW/torsion cycle with restrained changes.

Torsions may absorb small remaining conformational errors, but they should not be used to hide a systematic dimer/bulk inconsistency.

---

## 13. Define scientific acceptance criteria before selecting `fb_best_iterate`

Do not accept parameters solely because ForceBalance reports the lowest total objective.

Define fixed thresholds, for example:

```text
|density error| <= 0.5%
|Hvap error| <= 1–2%
dimer RMSE <= predefined physical tolerance
no unacceptable individual dimer outliers
no parameter at an unphysical bound
stable result across independent validation runs
```

- [ ] Evaluate every iteration against all acceptance thresholds.
- [ ] Construct a Pareto table of density, ΔH_vap, and dimer performance.
- [ ] Identify iterations that satisfy all thresholds.
- [ ] Validate candidate iterations using independent simulations.
- [ ] Do not automatically use the last iteration.
- [ ] Do not automatically use the minimum-total-objective iteration if it violates a required bulk-property threshold.

---

## 14. Decision tree for the next fit

### Case A: Estimator replay still disagrees with validation

- Stop.
- Fix the estimator, units, trajectory parsing, or Hamiltonian mismatch.
- Do not adjust target weights.

### Case B: Hvap and dimer gradients are strongly opposed

- Normalize the dimer target per configuration.
- Select a fixed dimer tolerance.
- Reduce the fixed dimer weight if necessary.
- Rebalance attractive/minimum/repulsive configurations.
- Investigate electrostatic and polarization component errors.
- Consider energy-decomposition-based fitting.

### Case C: Gradients are aligned but accepted steps worsen Hvap

- Check gradient correctness.
- Check predicted versus actual changes.
- Reduce trust radius.
- Strengthen regularization.
- Consider numerical gradients for sensitive parameters.

### Case D: Independent replicates disagree

- Improve equilibration and effective sampling.
- Use multiple seeds.
- Increase trajectory length only as justified by autocorrelation analysis.
- Recalculate gradient uncertainty.

### Case E: Hessian/SVD shows weakly determined parameter combinations

- Reduce the fitted parameter set.
- Tie equivalent atom classes.
- Freeze insensitive parameters.
- Add informative data or state points.
- Increase physical regularization.

### Case F: Zero or poor torsions distort conformational sampling

- Stop vdW fitting.
- Restore reasonable analog or preliminary fitted torsions.
- Restart the alternating torsion/vdW workflow.

---

## 15. Minimal recommended follow-up experiments

Do not launch many long fits before completing the gradient audit.

Prepare the following controlled comparisons:

### Run A — Reproducibility control

- Same corrected estimator.
- Same weights.
- Different random seed.
- Purpose: test sampling and gradient reproducibility.

### Run B — Normalized dimer target

- Same corrected estimator.
- Dimer target expressed as per-configuration RMSE.
- Fixed tolerance-based normalization.
- Same bulk weights.
- Purpose: remove dataset-size dependence.

### Run C — Reduced or stratified dimer influence

- Same corrected estimator.
- Separate attractive, near-minimum, and repulsive dimer groups.
- Fixed group weights.
- Purpose: test whether high-energy configurations drive the conflict.

Only run B/C after documenting the current per-target gradients and dimer leverage. Otherwise the result will show that a weight changed the fit but not explain why.

---

## 16. Final report required

Produce a concise report with these conclusions:

```text
1. Is the corrected Hvap estimator validated? YES/NO
2. Is the original ~3/2 RT bias fully explained? YES/NO
3. Are current Hvap oscillations caused primarily by:
   - target conflict,
   - dimer normalization,
   - dimer dataset composition,
   - gradient noise,
   - insufficient sampling,
   - optimizer step control,
   - parameter non-identifiability,
   - torsion coupling,
   - or another identified cause?
4. Which numerical evidence supports that conclusion?
5. Which parameters cause the Hvap excursions?
6. Which dimer configurations have the highest gradient leverage?
7. Do Hvap and dimer gradients conflict?
8. Does any candidate iteration satisfy all scientific thresholds?
9. What is the smallest justified change for the next run?
```

Do not use “dimer is 75% of the objective” as the sole explanation. The final conclusion must be supported by per-target gradients, parameter-step projections, and fixed-parameter validation.
