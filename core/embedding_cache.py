"""
=========================================================
Embedding Cache
=========================================================

Caches candidate and job embeddings to avoid recomputing
SentenceTransformer embeddings every run.

Author: Team Redrob
"""

import os
import pickle
from pathlib import Path

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from config import EMBEDDING_MODEL
from utils.logger import get_logger

logger = get_logger(__name__)


class EmbeddingCache:

    def __init__(self):

        self.cache_dir = Path("cache")
        self.cache_dir.mkdir(exist_ok=True)

        self.candidate_cache_file = (
            self.cache_dir / "candidate_embeddings.pkl"
        )

        self.job_cache_file = (
            self.cache_dir / "job_embedding.pkl"
        )

        logger.info("Loading embedding model...")

        self.model = SentenceTransformer(EMBEDDING_MODEL)

    # ------------------------------------------------------

    def encode_job(self, job_text: str):

        if self.job_cache_file.exists():

            logger.info("Loading cached job embedding...")

            with open(self.job_cache_file, "rb") as f:
                return pickle.load(f)

        logger.info("Creating job embedding...")

        embedding = self.model.encode(
            job_text,
            normalize_embeddings=True
        )

        with open(self.job_cache_file, "wb") as f:
            pickle.dump(embedding, f)

        return embedding

    # ------------------------------------------------------

    def encode_candidate(self, candidate_id: str, text: str):

        cache = {}

        if self.candidate_cache_file.exists():

            with open(self.candidate_cache_file, "rb") as f:
                cache = pickle.load(f)

        if candidate_id in cache:

            return cache[candidate_id]

        embedding = self.model.encode(
            text,
            normalize_embeddings=True
        )

        cache[candidate_id] = embedding

        with open(self.candidate_cache_file, "wb") as f:
            pickle.dump(cache, f)

        return embedding

    # ------------------------------------------------------

    @staticmethod
    def similarity(candidate_embedding, job_embedding):

        return float(

            cosine_similarity(

                [candidate_embedding],

                [job_embedding]

            )[0][0]

        )