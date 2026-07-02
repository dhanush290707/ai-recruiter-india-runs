"""
=========================================================
Candidate Ranker
=========================================================

Ranks all candidates for a given Job Description.

Author: Team Redrob
"""

from typing import List

from sklearn.metrics.pairwise import cosine_similarity

from core.hybrid_scorer import HybridScorer
from models.candidate_model import Candidate
from models.job_model import JobRequirements

from utils.logger import get_logger

logger = get_logger(__name__)


class Ranker:

    def __init__(self):

        logger.info("Ranker initialized.")

        self.scorer = HybridScorer()
        self.semantic_engine = self.scorer.semantic_engine

    # -------------------------------------------------------------

    def rank(
            self,
            candidates: List[Candidate],
            job: JobRequirements,
            top_k: int = 100
    ):

        logger.info(f"Scoring {len(candidates)} candidates...")

        job_embedding = self.semantic_engine.encode_job(job)

        candidate_embeddings = self.semantic_engine.encode_candidates(candidates)

        results = []

        for candidate, embedding in zip(candidates, candidate_embeddings):
            semantic_score = float(
                cosine_similarity(
                    [embedding],
                    [job_embedding]
                )[0][0]
            ) * 100

            result = self.scorer.score_with_semantic(
                candidate,
                job,
                semantic_score
            )

            result["candidate"] = candidate

            results.append(result)

        logger.info("Sorting candidates...")

        results.sort(
            key=lambda x: x["final_score"],
            reverse=True
        )

        for rank, result in enumerate(results, start=1):

            result["rank"] = rank

        return results[:top_k]