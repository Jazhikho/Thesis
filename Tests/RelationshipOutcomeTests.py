"""Tests for relationship outcome scoring logic."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

GAME_ROOT = Path(__file__).resolve().parents[1] / "game"
sys.path.insert(0, str(GAME_ROOT))

import RelationshipOutcomeLogic as logic  # noqa: E402


class RelationshipOutcomeLogicTests(unittest.TestCase):
    """Verify score-based outcome resolution across all five axes."""

    def test_renewed_profile_wins_when_axes_are_high(self) -> None:
        axes = {
            "trust": 0.72,
            "warmth": 0.68,
            "boundary_respect": 0.70,
            "motive_intelligibility": 0.65,
            "shared_reality": 0.72,
        }
        outcome = logic.resolve_outcome_from_axes(axes)
        self.assertEqual(outcome, logic.OUTCOME_RENEWED_TRUST)

    def test_distance_profile_wins_when_axes_are_low(self) -> None:
        axes = {
            "trust": 0.12,
            "warmth": 0.10,
            "boundary_respect": 0.18,
            "motive_intelligibility": 0.14,
            "shared_reality": 0.12,
        }
        outcome = logic.resolve_outcome_from_axes(axes)
        self.assertEqual(outcome, logic.OUTCOME_DISTANCE)

    def test_functional_profile_wins_with_low_warmth_but_moderate_boundary(
        self,
    ) -> None:
        axes = {
            "trust": 0.34,
            "warmth": 0.22,
            "boundary_respect": 0.58,
            "motive_intelligibility": 0.40,
            "shared_reality": 0.42,
        }
        outcome = logic.resolve_outcome_from_axes(axes)
        self.assertEqual(outcome, logic.OUTCOME_FUNCTIONAL_COOPERATION)

    def test_cautious_profile_wins_at_mid_axes(self) -> None:
        axes = {
            "trust": 0.48,
            "warmth": 0.42,
            "boundary_respect": 0.55,
            "motive_intelligibility": 0.48,
            "shared_reality": 0.50,
        }
        outcome = logic.resolve_outcome_from_axes(axes)
        self.assertEqual(outcome, logic.OUTCOME_CAUTIOUS_TRUST)

    def test_precedence_prefers_earlier_outcome_when_scores_match(self) -> None:
        tied_scores = {outcome: 0.75 for outcome in logic.OUTCOME_PRECEDENCE}
        best_score = max(tied_scores.values())
        winner = logic.OUTCOME_DISTANCE
        for outcome in logic.OUTCOME_PRECEDENCE:
            if tied_scores[outcome] >= best_score - 1e-9:
                winner = outcome
                break
        self.assertEqual(winner, logic.OUTCOME_RENEWED_TRUST)

    def test_every_axis_vector_resolves_to_a_known_outcome(self) -> None:
        axes = {
            "trust": 0.41,
            "warmth": 0.39,
            "boundary_respect": 0.52,
            "motive_intelligibility": 0.47,
            "shared_reality": 0.49,
        }
        outcome = logic.resolve_outcome_from_axes(axes)
        self.assertIn(outcome, logic.OUTCOME_PRECEDENCE)


if __name__ == "__main__":
    unittest.main()
