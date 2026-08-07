# Parameter Release Status

Numerical solvent force-field files are not included in this snapshot.

The internal parameter sets are provisional because they were fitted before the
ForceBalance Hvap estimator correction and have not completed a seven-solvent
corrected-estimator refit plus independent validation. They also contain records
whose third-party provenance and redistribution terms must be reviewed before
publication.

Future releases should include, for every molecule:

- a stable parameter-file checksum;
- the canonical base force-field identifier and checksum;
- project-authored additions separated from third-party records;
- source and method provenance by parameter family;
- fitted-variable and prior definitions;
- target values, uncertainties, weights, and denominators;
- optimizer and validation evidence; and
- an explicit scientific acceptance verdict.

Until those conditions are met, do not treat any internal or reported parameter
set as a validated production force field.
