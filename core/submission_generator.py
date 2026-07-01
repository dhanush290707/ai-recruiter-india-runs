"""
=========================================================
Submission Generator
=========================================================

Creates the final submission.csv file.

Author: Team Redrob
"""

import pandas as pd
from pathlib import Path

from utils.logger import get_logger

logger = get_logger(__name__)


class SubmissionGenerator:

    def __init__(self):
        # Project root (Redrob-AI-Ranker)

        project_root = Path(__file__).resolve().parent.parent

        self.output_dir = project_root / "outputs" / "submission"

        self.output_dir.mkdir(parents=True, exist_ok=True)

    # ---------------------------------------------------------

    def generate(
        self,
        ranked_candidates,
        filename="submission.csv"
    ):

        logger.info("Generating submission file...")

        rows = []

        for rank, candidate in enumerate(ranked_candidates, start=1):

            rows.append({

                "rank": rank,

                "candidate_id": candidate["candidate_id"],

                "score": round(candidate["final_score"], 4)

            })

        df = pd.DataFrame(rows)

        output_file = self.output_dir / filename

        df.to_csv(output_file, index=False)

        logger.info(f"Submission saved to {output_file}")

        return output_file