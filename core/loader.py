"""
=========================================================
Candidate Loader
=========================================================

Loads the candidate dataset from JSONL and converts it
into Candidate dataclass objects.

Author: Team Redrob
"""

import json
from pathlib import Path
from typing import List

from config import CANDIDATE_FILE

from models.candidate_model import (
    Candidate,
    Profile,
    CareerHistory,
    Education,
    Skill,
    Certification,
    Language,
    RedrobSignals,
)

from utils.logger import get_logger

logger = get_logger(__name__)


class CandidateLoader:

    def __init__(self, file_path: Path = CANDIDATE_FILE):
        self.file_path = file_path

    def load(self) -> List[Candidate]:
        """
        Load all candidates from the JSONL dataset.
        """

        candidates: List[Candidate] = []

        logger.info(f"Loading candidates from {self.file_path}")

        with open(self.file_path, "r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):

                try:

                    data = json.loads(line)

                    candidate = self._parse_candidate(data)

                    candidates.append(candidate)

                except Exception as error:

                    logger.error(
                        f"Error parsing candidate on line "
                        f"{line_number}: {error}"
                    )

        logger.info(f"Loaded {len(candidates)} candidates.")

        return candidates

    # -----------------------------------------------------

    def _parse_candidate(self, data: dict) -> Candidate:

        profile_data = data.get("profile", {})

        profile = Profile(**profile_data)

        career_history = [
            CareerHistory(**item)
            for item in data.get("career_history", [])
        ]

        education = [
            Education(**item)
            for item in data.get("education", [])
        ]

        skills = [
            Skill(**item)
            for item in data.get("skills", [])
        ]

        certifications = [
            Certification(**item)
            for item in data.get("certifications", [])
        ]

        languages = [
            Language(**item)
            for item in data.get("languages", [])
        ]

        signals = None

        if "redrob_signals" in data:
            signals = RedrobSignals(
                **data["redrob_signals"]
            )

        candidate = Candidate(

            candidate_id=data["candidate_id"],

            profile=profile,

            career_history=career_history,

            education=education,

            skills=skills,

            certifications=certifications,

            languages=languages,

            redrob_signals=signals,
        )

        return candidate