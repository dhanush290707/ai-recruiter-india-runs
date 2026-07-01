"""
=========================================================
Rule Based Scoring Engine
=========================================================

Computes deterministic scores based on the explicit
requirements mentioned in the Job Description.

Author: Team Redrob
"""

from models.candidate_model import Candidate
from models.job_model import JobRequirements
from utils.logger import get_logger

logger = get_logger(__name__)


class RuleEngine:

    def __init__(self):
        logger.info("Rule Engine initialized.")

    # --------------------------------------------------

    def score(self, candidate: Candidate, job: JobRequirements) -> float:

        score = 0.0

        score += self._experience_score(candidate, job)
        score += self._skill_score(candidate, job)
        score += self._location_score(candidate, job)
        score += self._work_mode_score(candidate)
        score += self._notice_period_score(candidate)

        return min(score, 100)

    # --------------------------------------------------

    def _experience_score(
        self,
        candidate: Candidate,
        job: JobRequirements
    ) -> float:

        years = candidate.profile.years_of_experience

        if years >= job.required_experience_min:
            return 30.0

        if years >= job.required_experience_min - 1:
            return 20.0

        return 5.0

    # --------------------------------------------------

    def _skill_score(
            self,
            candidate: Candidate,
            job: JobRequirements
    ) -> float:

        candidate_skills = {
            skill.name.lower()
            for skill in candidate.skills
        }

        score = 0.0

        skill_groups = {

            "python": (
                ["python", "fastapi", "flask", "django"],
                8
            ),

            "llm": (
                [
                    "llm",
                    "gpt",
                    "bert",
                    "transformers",
                    "llama",
                    "mistral",
                    "openai"
                ],
                12
            ),

            "retrieval": (
                [
                    "retrieval",
                    "rag",
                    "bm25",
                    "dense retrieval",
                    "hybrid search"
                ],
                15
            ),

            "ranking": (
                [
                    "ranking",
                    "learning to rank",
                    "recommendation",
                    "recommender"
                ],
                12
            ),

            "embeddings": (
                [
                    "embeddings",
                    "sentence transformers",
                    "sentence-transformers"
                ],
                10
            ),

            "vector_db": (
                [
                    "faiss",
                    "pinecone",
                    "milvus",
                    "weaviate",
                    "qdrant",
                    "elasticsearch",
                    "opensearch"
                ],
                10
            ),

            "production_ai": (
                [
                    "docker",
                    "kubernetes",
                    "mlflow",
                    "airflow",
                    "serving",
                    "deployment",
                    "production"
                ],
                10
            ),

            "fine_tuning": (
                [
                    "lora",
                    "qlora",
                    "peft",
                    "fine tuning",
                    "fine-tuning"
                ],
                6
            ),

        }

        max_score = sum(weight for _, weight in skill_groups.values())

        for aliases, weight in skill_groups.values():

            if any(alias in candidate_skills for alias in aliases):
                score += weight

        return (score / max_score) * 40

    # --------------------------------------------------

    def _location_score(
        self,
        candidate: Candidate,
        job: JobRequirements
    ) -> float:

        if candidate.profile.location in job.preferred_locations:
            return 10

        if candidate.redrob_signals:

            if candidate.redrob_signals.willing_to_relocate:
                return 8

        return 2

    # --------------------------------------------------

    def _work_mode_score(
        self,
        candidate: Candidate
    ) -> float:

        if not candidate.redrob_signals:
            return 0

        mode = candidate.redrob_signals.preferred_work_mode.lower()

        if mode == "hybrid":
            return 10

        if mode == "onsite":
            return 8

        return 5

    # --------------------------------------------------

    def _notice_period_score(
        self,
        candidate: Candidate
    ) -> float:

        if not candidate.redrob_signals:
            return 0

        days = candidate.redrob_signals.notice_period_days

        if days <= 30:
            return 10

        if days <= 60:
            return 7

        if days <= 90:
            return 4

        return 1