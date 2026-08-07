#!/usr/bin/env python3
"""Read-only SVD/eigenanalysis of archived ForceBalance target Hessians.

The script reconstructs the data Hessian as
H_liquid + w_dimer H_dimer.  With normalize_weights=no this is the exact
target-level Gauss--Newton Hessian persisted by the archived objective files.
It also reports H_data + 2*penalty_additive*I, keeping prior curvature separate.
For every archived step with a successor it projects the accepted displacement onto
the eight softest and two stiffest data-Hessian eigenvectors.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import pickle
import re
from pathlib import Path

import numpy as np


def option_value(text: str, key: str) -> float:
    match = re.search(rf"^\s*{re.escape(key)}\s+([^\s#]+)", text, re.MULTILINE)
    if match is None:
        raise ValueError(f"Missing {key} in dol.in")
    return float(match.group(1))


def dimer_weight(text: str) -> float:
    block = re.search(r"\$target\s+name\s+dol-water-ix(.*?)\$end", text, re.DOTALL)
    if block is None:
        raise ValueError("Missing dol-water-ix target block")
    return option_value(block.group(1), "weight")


def labels_from_input(text: str) -> list[str]:
    block = re.search(r"read_mvals(.*?)/read_mvals", text, re.DOTALL)
    if block is None:
        raise ValueError("Missing read_mvals block")
    labels = []
    for line in block.group(1).splitlines():
        if ":" in line:
            labels.append(line.split(":", 1)[1].strip())
    return labels


def load_objective(path: Path) -> dict[str, np.ndarray]:
    with gzip.open(path, "rb") as handle:
        return pickle.load(handle)


def load_mvals(path: Path) -> np.ndarray:
    return np.atleast_1d(np.loadtxt(path, dtype=float))


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--key-iterations", default="0,7,19")
    args = parser.parse_args()

    archive = args.archive.resolve()
    text = (archive / "dol.in").read_text()
    labels = labels_from_input((archive / "dol.sav").read_text())
    w_dimer = dimer_weight(text)
    penalty = option_value(text, "penalty_additive")
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    key_iterations = {int(value) for value in args.key_iterations.split(",")}

    rows: list[dict[str, object]] = []
    mode_rows: list[dict[str, object]] = []
    step_rows: list[dict[str, object]] = []
    for liquid_path in sorted((archive / "dol.tmp" / "dol-liquid").glob("iter_*/objective.p")):
        iteration = int(liquid_path.parent.name.split("_")[1])
        dimer_path = archive / "dol.tmp" / "dol-water-ix" / liquid_path.parent.name / "objective.p"
        liquid = load_objective(liquid_path)
        dimer = load_objective(dimer_path)
        h_liquid = np.asarray(liquid["H"], dtype=float)
        h_dimer = w_dimer * np.asarray(dimer["H"], dtype=float)
        h_data = (h_liquid + h_dimer + (h_liquid + h_dimer).T) / 2.0
        h_prior = 2.0 * penalty * np.eye(h_data.shape[0])
        values, vectors = np.linalg.eigh(h_data)
        # Keep eigvalsh for the byte-stable summary, but independently diagonalize
        # Hdata + prior for the projection comparison.  For an isotropic L2
        # shift the eigenspaces must agree analytically; this numerical check
        # would nevertheless detect a non-isotropic future prior contribution.
        full_values = np.linalg.eigvalsh(h_data + h_prior)
        _, full_vectors = np.linalg.eigh(h_data + h_prior)
        rank = int(np.count_nonzero(values > values[-1] * 1.0e-8))
        rows.append(
            {
                "iteration": iteration,
                "data_eigenvalue_min": values[0],
                "data_eigenvalue_max": values[-1],
                "data_condition": values[-1] / values[0],
                "data_rank": rank,
                "dimer_trace_fraction": np.trace(h_dimer) / np.trace(h_data),
                "data_plus_prior_eigenvalue_min": full_values[0],
                "data_plus_prior_eigenvalue_max": full_values[-1],
                "data_plus_prior_condition": full_values[-1] / full_values[0],
            }
        )
        if iteration in key_iterations:
            min_mode = vectors[:, 0]
            if min_mode[np.argmax(np.abs(min_mode))] < 0:
                min_mode *= -1.0
            for parameter, component in zip(labels, min_mode):
                mode_rows.append(
                    {
                        "iteration": iteration,
                        "parameter": parameter,
                        "weakest_data_mode_component": component,
                    }
                )
        mvals_path = liquid_path.parent / "mvals.txt"
        next_mvals_path = liquid_path.parent.parent / f"iter_{iteration + 1:04d}" / "mvals.txt"
        if next_mvals_path.exists():
            step = load_mvals(next_mvals_path) - load_mvals(mvals_path)
            step_norm_sq = float(np.dot(step, step))
            data_coordinates = vectors.T @ step
            full_coordinates = full_vectors.T @ step
            step_rows.append(
                {
                    "iteration": iteration,
                    "step_norm": np.sqrt(step_norm_sq),
                    "data_fraction_softest_8": np.sum(data_coordinates[:8] ** 2) / step_norm_sq,
                    "data_fraction_stiffest_2": np.sum(data_coordinates[8:] ** 2) / step_norm_sq,
                    "full_fraction_softest_8": np.sum(full_coordinates[:8] ** 2) / step_norm_sq,
                    "full_fraction_stiffest_2": np.sum(full_coordinates[8:] ** 2) / step_norm_sq,
                }
            )

    write_csv(
        output / "hessian_svd_summary.csv",
        list(rows[0]),
        rows,
    )
    write_csv(
        output / "hessian_weakest_modes.csv",
        list(mode_rows[0]),
        mode_rows,
    )
    write_csv(
        output / "hessian_step_projections.csv",
        list(step_rows[0]),
        step_rows,
    )
    print(f"dimer_weight={w_dimer:.7g}")
    print(f"penalty_additive={penalty:.7g}; prior_hessian_diagonal={2.0 * penalty:.7g}")
    print(f"wrote {len(rows)} Hessians and {len(step_rows)} accepted-step projections to {output}")


if __name__ == "__main__":
    main()
