"""
=========================================================
Submission Generator
=========================================================

Creates the final submission.csv file.

Author: Team Redrob
"""

from pathlib import Path

import pandas as pd

from core.reason_generator import ReasonGenerator
from utils.logger import get_logger

logger = get_logger(__name__)


class SubmissionGenerator:

    def __init__(self):

        # Project root (Redrob-AI-Ranker)
        project_root = Path(__file__).resolve().parent.parent

        self.output_dir = project_root / "outputs" / "submission"
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.reason_generator = ReasonGenerator()

    # ---------------------------------------------------------

    def generate(
            self,
            ranked_candidates,
            filename="submission.csv"
    ):

        logger.info("Generating submission file...")

        rows = []

        # Highest score for normalization
        scores = [
            candidate["final_score"]
            for candidate in ranked_candidates
        ]

        max_score = max(scores)
        min_score = min(scores)

        for rank, candidate in enumerate(ranked_candidates, start=1):
            if max_score == min_score:
                normalized_score = 1.0000
            else:
                normalized_score = round(

                    (candidate["final_score"] - min_score)
                    /
                    (max_score - min_score),
                    4
                )

            reasoning = self.reason_generator.generate(
                candidate["candidate"]
            )

            rows.append({

                "candidate_id": candidate["candidate_id"],

                "rank": rank,

                "score": normalized_score,

                "reasoning": reasoning

            })

        df = pd.DataFrame(
            rows,
            columns=[
                "candidate_id",
                "rank",
                "score",
                "reasoning"
            ]
        )

        output_file = self.output_dir / filename

        df.to_csv(
            output_file,
            index=False
        )

        logger.info(f"Submission saved to {output_file}")

        return output_file