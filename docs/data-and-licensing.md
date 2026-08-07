# Data, Licensing, and Redistribution

## Project-authored material

No project-level license has yet been selected. Under default copyright, public
availability is not the same as permission to reproduce, modify, or redistribute.
Prospective users and contributors should contact the maintainer before reuse.

## Third-party software and databases

The internal workflow depends on third-party software and force-field databases,
including ForceBalance and Tinker resources. This repository redistributes only a
small ForceBalance-derived patch and the corresponding BSD license notice. It does
not redistribute canonical Tinker parameter databases or provisional parameter
files that incorporate third-party-derived records.

Obtain external software and parameter databases directly from their official
distributions and follow their current terms:

- ForceBalance: <https://github.com/leeping/forcebalance>
- Tinker: <https://github.com/TinkerTools/tinker>
- Tinker installation and license notes:
  <https://dasher.wustl.edu/tinker/distribution/doc/sphinx/tinker/_build/html/text/installation.html>

## Large and unpublished artifacts

Raw MD/QM output, trajectories, checkpoints, optimizer scratch trees, scheduler
logs, and live run state are intentionally excluded. A future artifact release must
use immutable checksums, an independent storage location, explicit provenance, and
an access policy appropriate to the underlying software and data.

## Numerical force fields

The internal seven-solvent parameter files are withheld for two independent
reasons: the scientific fits remain provisional after the Hvap estimator correction,
and several records require a third-party provenance and redistribution review.
This boundary prevents a public snapshot from being mistaken for a validated
production force field.
