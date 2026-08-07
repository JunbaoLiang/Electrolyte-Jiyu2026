# ForceBalance Hvap Patch

`forcebalance-hvap-potential-energy.patch` is the reviewed local change against a
ForceBalance 1.9.6-era `src/liquid.py`.

The patch stores liquid and gas potential-energy arrays and uses them for the
vaporization-enthalpy value and gradient. Total-energy enthalpy remains available
for other thermodynamic targets, and MBAR/reweighting logic is unchanged.

Source checksums used to construct the patch:

```text
unpatched liquid.py  9a27aa518d717f7c24b188553b0de19664a93dd9773c6fcec13a7722ba7d4f2e
patched liquid.py    9dd30588d3d9a93f8c9330c51bfe444f1ed99ac28bcf67e20819739adf3c8715
```

The source comment uses `3/2 RT` as a compact description. For the archived
216-molecule liquid box, the exact finite-box expectation is
`3/2 RT (1 - 1/216) = 3.70122 kJ/mol` at 298.15 K.

Apply only after verifying the target ForceBalance version and reviewing the full
diff:

```bash
cd /path/to/forcebalance
patch --dry-run -p1 < /path/to/forcebalance-hvap-potential-energy.patch
patch -p1 < /path/to/forcebalance-hvap-potential-energy.patch
```

Run estimator, gradient, Cp/thermal-expansion, and MBAR regression tests in the
target installation. This patch is evidence from a research workflow, not an
upstream release.
