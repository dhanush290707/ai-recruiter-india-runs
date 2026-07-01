"""
=========================================================
Hybrid Scoring Engine (Version 2)
=========================================================

Combines Semantic, Rule, Behaviour, Consistency
and Feature Bonus into one final score.

Author: Team Redrob
"""

from core.semantic_engine import SemanticEngine
from core.rule_engine import RuleEngine
from core.behavior_engine import BehaviorEngine
from core.consistency_engine import ConsistencyEngine
from core.feature_engineering import FeatureEngineering

from models.candidate_model import Candidate
from models.job_model import JobRequirements

from utils.logger import get_logger

logger = get_logger(__name__)


class HybridScorer:

    def __init__(self):

        logger.info("Initializing Hybrid Scorer V2...")

        self.semantic_engine = SemanticEngine()
        self.rule_engine = RuleEngine()
        self.behavior_engine = BehaviorEngine()
        self.consistency_engine = ConsistencyEngine()
        self.feature_engineering = FeatureEngineering()

        logger.info("Hybrid Scorer Ready.")

    # -----------------------------------------------------

    def score_with_semantic(
            self,
            candidate: Candidate,
            job: JobRequirements,
            semantic_score: float
    ):

        features = self.feature_engineering.build(candidate)

        rule_score = self.rule_engine.score(
            candidate,
            job
        )

        behavior_score = self.behavior_engine.score(
            features
        )

        consistency_score = self.consistency_engine.score(
            candidate,
            features
        )

        feature_bonus = self._feature_bonus(features)

        final_score = (

                semantic_score * 0.45 +

                rule_score * 0.25 +

                behavior_score * 0.15 +

                consistency_score * 0.10 +

                feature_bonus * 0.05

        )

        final_score = min(final_score, 100)

        return {

            "candidate_id": candidate.candidate_id,

            "semantic_score": round(semantic_score, 2),

            "rule_score": round(rule_score, 2),

            "behavior_score": round(behavior_score, 2),

            "consistency_score": round(consistency_score, 2),

            "feature_bonus": round(feature_bonus, 2),

            "final_score": round(final_score, 2)

        }

    def score(
            self,
            candidate: Candidate,
            job: JobRequirements
    ):

        semantic_score = (
                self.semantic_engine.similarity(
                    candidate,
                    job
                ) * 100
        )

        return self.score_with_semantic(
            candidate,
            job,
            semantic_score
        )

    # -----------------------------------------------------

    def _feature_bonus(self, features):

        bonus = 0.0

        # -------------------------
        # Strong AI Stack
        # -------------------------

        if features.python:
            bonus += 10

        if features.llm:
            bonus += 10

        if features.retrieval:
            bonus += 10

        if features.ranking:
            bonus += 10

        if features.vector_database:
            bonus += 10

        # -------------------------
        # Product Company
        # -------------------------

        bonus += min(
            features.product_company_score * 5,
            15
        )

        # -------------------------
        # Penalize Consulting-only
        # -------------------------

        bonus -= min(
            features.consulting_score * 3,
            10
        )

        # -------------------------
        # Profile Quality
        # -------------------------

        if features.profile_completion >= 90:
            bonus += 8

        elif features.profile_completion >= 80:
            bonus += 5

        # -------------------------
        # Recruiter Response
        # -------------------------

        if features.recruiter_response_rate >= 0.7:
            bonus += 8

        elif features.recruiter_response_rate >= 0.5:
            bonus += 5

        # -------------------------
        # GitHub Activity
        # -------------------------

        if features.github_activity >= 8:
            bonus += 5

        # -------------------------
        # Notice Period
        # -------------------------

        if features.notice_period <= 30:
            bonus += 5

        elif features.notice_period <= 60:
            bonus += 3

        return max(min(bonus, 20), 0)