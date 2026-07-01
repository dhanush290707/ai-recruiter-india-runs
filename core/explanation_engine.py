"""
=========================================================
Explanation Engine
=========================================================

Generates human-readable explanations for why a
candidate received a particular score.

Author: Team Redrob
"""

from core.feature_engineering import CandidateFeatures
from models.candidate_model import Candidate
from models.job_model import JobRequirements


class ExplanationEngine:

    def __init__(self):
        pass

    # -----------------------------------------------------

    def generate(
            self,
            candidate: Candidate,
            features: CandidateFeatures,
            scores: dict,
            job: JobRequirements
    ):

        strengths = []
        weaknesses = []

        # --------------------------------------------
        # Semantic
        # --------------------------------------------

        if scores["semantic_score"] >= 80:
            strengths.append(
                "Excellent semantic match with the Job Description."
            )

        elif scores["semantic_score"] >= 65:
            strengths.append(
                "Good semantic alignment with the Job Description."
            )

        else:
            weaknesses.append(
                "Low semantic similarity with the Job Description."
            )

        # --------------------------------------------
        # Skills
        # --------------------------------------------

        if features.python:
            strengths.append("Strong Python background.")

        if features.llm:
            strengths.append("Experience with LLM technologies.")

        if features.retrieval:
            strengths.append("Retrieval/Search experience detected.")

        if features.ranking:
            strengths.append("Ranking or Recommendation experience.")

        if features.vector_database:
            strengths.append("Vector Database experience.")

        # --------------------------------------------
        # Behaviour
        # --------------------------------------------

        if features.profile_completion >= 90:
            strengths.append("Highly complete profile.")

        elif features.profile_completion < 60:
            weaknesses.append("Incomplete profile.")

        if features.recruiter_response_rate >= 0.70:
            strengths.append("Excellent recruiter response rate.")

        elif features.recruiter_response_rate < 0.25:
            weaknesses.append("Low recruiter response rate.")

        if features.github_activity >= 8:
            strengths.append("Strong GitHub activity.")

        elif features.github_activity < 3:
            weaknesses.append("Limited GitHub activity.")

        # --------------------------------------------
        # Notice Period
        # --------------------------------------------

        if features.notice_period <= 30:
            strengths.append("Short notice period.")

        elif features.notice_period >= 90:
            weaknesses.append("Long notice period.")

        # --------------------------------------------
        # Open To Work
        # --------------------------------------------

        if features.open_to_work:
            strengths.append("Candidate is open to work.")
        else:
            weaknesses.append("Candidate is not actively looking.")

        # --------------------------------------------
        # Relocation
        # --------------------------------------------

        if features.willing_to_relocate:
            strengths.append("Willing to relocate.")

        # --------------------------------------------
        # Product Company
        # --------------------------------------------

        if features.product_company_score > 0:
            strengths.append(
                "Previous product company experience."
            )

        # --------------------------------------------
        # Consulting
        # --------------------------------------------

        if features.consulting_score > 2:
            weaknesses.append(
                "Mostly consulting-company experience."
            )

        # --------------------------------------------
        # Experience
        # --------------------------------------------

        if features.years_of_experience >= job.required_experience_min:
            strengths.append(
                f"{features.years_of_experience:.1f} years of experience."
            )
        else:
            weaknesses.append(
                "Below preferred experience."
            )

        return {

            "candidate_id": candidate.candidate_id,

            "strengths": strengths,

            "weaknesses": weaknesses,

            "summary":

                f"{len(strengths)} strengths, "
                f"{len(weaknesses)} weaknesses."

        }