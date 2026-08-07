# ForceBalance Hessian/SVD Diagnostic

`reconstruct_hessian_svd.py` rebuilds the archived data Hessian as

```text
H_data = H_liquid + w_dimer * H_dimer
H_full = H_data + 2 * penalty_additive * I
```

It reads the target weight and additive penalty from the archived ForceBalance
input, diagonalizes the persisted Gauss–Newton Hessians, and projects each accepted
parameter displacement onto the eight softest and two stiffest data directions.

## Required private archive layout

```text
ARCHIVE/
  dol.in
  dol.sav
  dol.tmp/
    dol-liquid/iter_XXXX/{objective.p,mvals.txt}
    dol-water-ix/iter_XXXX/objective.p
```

## Usage

```bash
python analysis/forcebalance-vdw/reconstruct_hessian_svd.py \
  --archive /path/to/ARCHIVE \
  --output-dir /tmp/hessian-svd
```

Dependencies: Python 3.9 or newer and NumPy. The `objective.p` files are trusted
pickle inputs and must never be loaded from an untrusted source.

The checked-in `results/` directory contains the reviewed 21-iteration summary,
selected weakest modes, and 20 accepted-step projections. The raw archive is not
published.
