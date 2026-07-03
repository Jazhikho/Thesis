"""
Pure-Python outcome scoring for Iria relationship axes.

Used by the Ren'Py runtime and standalone tests. All axis values are expected
in the closed interval [0.0, 1.0].
"""

from __future__ import annotations

from typing import Dict, List, Mapping, Tuple

AXIS_NAMES: Tuple[str, ...] = (
    "trust",
    "warmth",
    "boundary_respect",
    "motive_intelligibility",
    "shared_reality",
)

OUTCOME_RENEWED_TRUST = "RENEWED_TRUST"
OUTCOME_CAUTIOUS_TRUST = "CAUTIOUS_TRUST"
OUTCOME_FUNCTIONAL_COOPERATION = "FUNCTIONAL_COOPERATION"
OUTCOME_DISTANCE = "DISTANCE"

OUTCOME_PRECEDENCE: Tuple[str, ...] = (
    OUTCOME_RENEWED_TRUST,
    OUTCOME_CAUTIOUS_TRUST,
    OUTCOME_FUNCTIONAL_COOPERATION,
    OUTCOME_DISTANCE,
)

# Target centroids and per-axis weights for similarity scoring.
OUTCOME_PROFILES: Dict[str, Dict[str, object]] = {
    OUTCOME_RENEWED_TRUST: {
        "centroid": {
            "trust": 0.72,
            "warmth": 0.68,
            "boundary_respect": 0.70,
            "motive_intelligibility": 0.65,
            "shared_reality": 0.72,
        },
        "weights": {
            "trust": 1.25,
            "warmth": 1.15,
            "boundary_respect": 1.0,
            "motive_intelligibility": 1.0,
            "shared_reality": 1.2,
        },
    },
    OUTCOME_CAUTIOUS_TRUST: {
        "centroid": {
            "trust": 0.48,
            "warmth": 0.42,
            "boundary_respect": 0.55,
            "motive_intelligibility": 0.48,
            "shared_reality": 0.50,
        },
        "weights": {
            "trust": 1.2,
            "warmth": 1.0,
            "boundary_respect": 1.05,
            "motive_intelligibility": 1.1,
            "shared_reality": 1.15,
        },
    },
    OUTCOME_FUNCTIONAL_COOPERATION: {
        "centroid": {
            "trust": 0.34,
            "warmth": 0.24,
            "boundary_respect": 0.58,
            "motive_intelligibility": 0.42,
            "shared_reality": 0.44,
        },
        "weights": {
            "trust": 1.0,
            "warmth": 1.25,
            "boundary_respect": 1.1,
            "motive_intelligibility": 0.95,
            "shared_reality": 1.0,
        },
    },
    OUTCOME_DISTANCE: {
        "centroid": {
            "trust": 0.14,
            "warmth": 0.12,
            "boundary_respect": 0.22,
            "motive_intelligibility": 0.18,
            "shared_reality": 0.16,
        },
        "weights": {
            "trust": 1.2,
            "warmth": 1.2,
            "boundary_respect": 0.9,
            "motive_intelligibility": 0.9,
            "shared_reality": 1.1,
        },
    },
}


def score_outcome_for_axes(axes: Mapping[str, float], outcome: str) -> float:
    """
    Purpose: Score how well the current axis vector matches an outcome profile.

    Parameters:
        axes: Current relationship axis values.
        outcome: One of the OUTCOME_* constants.

    Returns:
        Weighted similarity score in roughly [0.0, 1.0]; higher is a better fit.
    """
    profile = OUTCOME_PROFILES[outcome]
    centroid = profile["centroid"]
    weights = profile["weights"]
    score = 0.0
    weight_total = 0.0

    for axis_name in AXIS_NAMES:
        axis_weight = float(weights[axis_name])
        target = float(centroid[axis_name])
        actual = float(axes[axis_name])
        similarity = 1.0 - abs(actual - target)
        score += axis_weight * similarity
        weight_total += axis_weight

    if weight_total <= 0.0:
        return 0.0

    return score / weight_total


def resolve_outcome_from_axes(axes: Mapping[str, float]) -> str:
    """
    Purpose: Pick the best-fitting stable outcome using score plus precedence.

    Parameters:
        axes: Current relationship axis values.

    Returns:
        The winning outcome constant. Ties break in OUTCOME_PRECEDENCE order
        (renewed trust wins over cautious trust, and so on).
    """
    scores: Dict[str, float] = {}
    for outcome in OUTCOME_PRECEDENCE:
        scores[outcome] = score_outcome_for_axes(axes, outcome)

    best_score = max(scores.values())

    for outcome in OUTCOME_PRECEDENCE:
        if scores[outcome] >= best_score - 1e-9:
            return outcome

    return OUTCOME_DISTANCE
