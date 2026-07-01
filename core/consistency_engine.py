"""
=========================================================
Consistency Engine
=========================================================

Evaluates whether a candidate profile is internally
consistent.

Author: Team Redrob
"""

from core.feature_engineering import CandidateFeatures
from models.candidate_model import Candidate
from utils.logger import get_logger

logger = get_logger(__name__)


class ConsistencyEngine:

    def __init__(self):
        logger.info("Consistency Engine initialized.")

    # ---------------------------------------------------------

    def score(
        self,
        candidate: Candidate,
        features: CandidateFeatures
    ) -> float:

        score = 0.0

        score += self._experience_consistency(candidate)

        score += self._skill_consistency(features)

        score += self._career_consistency(candidate)

        score += self._education_consistency(candidate)

        return round(min(score, 100), 2)

    # ---------------------------------------------------------

    def _experience_consistency(
        self,
        candidate: Candidate
    ) -> float:

        years = candidate.profile.years_of_experience

        jobs = len(candidate.career_history)

        if jobs == 0:
            return 0

        avg = years / jobs

        if avg >= 2:
            return 25

        if avg >= 1:
            return 18

        return 8

    # ---------------------------------------------------------

    def _skill_consistency(
        self,
        features: CandidateFeatures
    ) -> float:

        score = 0

        if features.python:
            score += 5

        if features.llm:
            score += 5

        if features.retrieval:
            score += 5

        if features.ranking:
            score += 5

        if features.vector_database:
            score += 5

        return score

    # ---------------------------------------------------------

    def _career_consistency(
        self,
        candidate: Candidate
    ) -> float:

        score = 0

        ai_keywords = [
            "ai",
            "ml",
            "machine learning",
            "data scientist",
            "deep learning",
            "nlp",
            "llm",
            "research",
            "engineer"
        ]

        for job in candidate.career_history:

            title = job.title.lower()

            if any(keyword in title for keyword in ai_keywords):
                score += 8

        return min(score, 30)

    # ---------------------------------------------------------

    def _education_consistency(
        self,
        candidate: Candidate
    ) -> float:

        if len(candidate.education) >= 1:
            return 20

        return 5