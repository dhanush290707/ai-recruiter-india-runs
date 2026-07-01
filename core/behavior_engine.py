"""
=========================================================
Behavior Engine
=========================================================

Scores candidate behaviour using Redrob signals.

Author: Team Redrob
"""

from core.feature_engineering import CandidateFeatures
from utils.logger import get_logger

logger = get_logger(__name__)


class BehaviorEngine:

    def __init__(self):
        logger.info("Behavior Engine initialized.")

    def score(self, features: CandidateFeatures) -> float:

        score = 0.0

        # --------------------------------------------------
        # Profile Completeness (20)
        # --------------------------------------------------

        score += (features.profile_completion / 100.0) * 20

        # --------------------------------------------------
        # Recruiter Response Rate (20)
        # --------------------------------------------------

        score += features.recruiter_response_rate * 20

        # --------------------------------------------------
        # GitHub Activity (15)
        # --------------------------------------------------

        score += min(features.github_activity, 10) / 10 * 15

        # --------------------------------------------------
        # Profile Views (15)
        # --------------------------------------------------

        score += min(features.profile_views, 500) / 500 * 15

        # --------------------------------------------------
        # Notice Period (10)
        # --------------------------------------------------

        if features.notice_period <= 30:
            score += 10

        elif features.notice_period <= 60:
            score += 7

        elif features.notice_period <= 90:
            score += 4

        # --------------------------------------------------
        # Open To Work (10)
        # --------------------------------------------------

        if features.open_to_work:
            score += 10

        # --------------------------------------------------
        # Relocation (10)
        # --------------------------------------------------

        if features.willing_to_relocate:
            score += 10

        return round(score, 2)