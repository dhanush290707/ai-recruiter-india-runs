"""
=========================================================
Semantic Matching Engine
=========================================================

Computes semantic similarity between the Job Description
and Candidate profiles using Sentence Transformers.

Author: Team Redrob
"""

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from config import EMBEDDING_MODEL
from models.candidate_model import Candidate
from models.job_model import JobRequirements
from utils.logger import get_logger

logger = get_logger(__name__)


class SemanticEngine:

    def __init__(self):

        logger.info(f"Loading embedding model: {EMBEDDING_MODEL}")

        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.job_embedding = None

    # ---------------------------------------------------------

    def build_candidate_text(self, candidate: Candidate) -> str:
        """
        Convert candidate information into a single text document.
        """

        sections = []

        sections.append(candidate.profile.headline)

        sections.append(candidate.profile.summary)

        sections.append(candidate.profile.current_title)

        sections.append(candidate.profile.current_industry)

        # Skills
        if candidate.skills:

            skills = ", ".join(skill.name for skill in candidate.skills)

            sections.append(skills)

        # Career descriptions
        for job in candidate.career_history:

            sections.append(job.title)

            sections.append(job.description)

        return "\n".join(sections)

    # ---------------------------------------------------------

    def build_job_text(self, job: JobRequirements) -> str:
        """
        Convert parsed job into one semantic document.
        """

        parts = []

        parts.append(job.title)

        parts.append(job.description)

        parts.extend(job.required_skills)

        parts.extend(job.preferred_skills)

        parts.extend(job.must_have)

        return "\n".join(parts)

    # ---------------------------------------------------------
    # ---------------------------------------------------------

    def encode_job(self, job: JobRequirements):

        """
        Encode the job description once and cache it.
        """

        if self.job_embedding is None:

            job_text = self.build_job_text(job)

            self.job_embedding = self.model.encode(
                job_text,
                normalize_embeddings=True
            )

        return self.job_embedding

    # ---------------------------------------------------------

    def encode_candidates(self, candidates):

        """
        Batch encode candidate profiles.
        """

        candidate_texts = [
            self.build_candidate_text(candidate)
            for candidate in candidates
        ]

        embeddings = self.model.encode(
            candidate_texts,
            normalize_embeddings=True,
            batch_size=128,
            show_progress_bar=True
        )

        return embeddings

    # ---------------------------------------------------------

    def similarity(
        self,
        candidate: Candidate,
        job: JobRequirements,
    ) -> float:

        candidate_embedding = self.model.encode(
            self.build_candidate_text(candidate),
            normalize_embeddings=True
        )

        job_embedding = self.encode_job(job)

        score = cosine_similarity(
            [candidate_embedding],
            [job_embedding]
        )[0][0]

        return float(score)