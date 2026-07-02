"""
=========================================================
Redrob AI Ranker
=========================================================

Main entry point.

Author: Team DAGR
"""

import time

from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.ranker import Ranker
from core.submission_generator import SubmissionGenerator

from utils.logger import get_logger

logger = get_logger(__name__)


def main():

    start = time.time()

    logger.info("=" * 60)
    logger.info("REDROB AI RANKER")
    logger.info("=" * 60)

    # ---------------------------------------
    # Load Candidates
    # ---------------------------------------

    logger.info("Loading candidates...")

    loader = CandidateLoader()

    candidates = loader.load()

    logger.info(f"Loaded {len(candidates)} candidates.")

    # ---------------------------------------
    # Parse Job
    # ---------------------------------------

    logger.info("Parsing Job Description...")

    parser = JobParser()

    job = parser.parse()

    # ---------------------------------------
    # Rank Candidates
    # ---------------------------------------

    logger.info("Ranking candidates...")

    ranker = Ranker()

    results = ranker.rank(

        candidates[:1000],

        job,

        top_k=100

    )

    # ---------------------------------------
    # Save Submission
    # ---------------------------------------

    logger.info("Generating submission...")

    generator = SubmissionGenerator()

    path = generator.generate(results)

    logger.info(f"Submission written to:\n{path}")

    end = time.time()

    logger.info(f"Completed in {(end-start):.2f} seconds")


if __name__ == "__main__":
    main()