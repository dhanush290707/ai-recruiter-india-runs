"""
=========================================================
Feature Engineering Engine
=========================================================

Converts Candidate objects into structured numerical
features used by the scoring engines.

Author: Team Redrob
"""

from dataclasses import dataclass
from typing import List

from models.candidate_model import Candidate


# ==========================================================
# Candidate Features
# ==========================================================

@dataclass
class CandidateFeatures:

    # ---------- Experience ----------
    years_of_experience: float
    number_of_jobs: int
    average_job_duration: float

    # ---------- Skills ----------
    total_skills: int
    python: int
    llm: int
    retrieval: int
    ranking: int
    vector_database: int

    # ---------- Education ----------
    education_count: int

    # ---------- Behaviour ----------
    profile_completion: float
    recruiter_response_rate: float
    github_activity: float
    profile_views: int
    notice_period: int

    # ---------- Career ----------
    product_company_score: float
    consulting_score: float

    # ---------- Misc ----------
    open_to_work: bool
    willing_to_relocate: bool


# ==========================================================
# Feature Engineering
# ==========================================================

class FeatureEngineering:

    PRODUCT_COMPANIES = {
        "google",
        "microsoft",
        "amazon",
        "netflix",
        "uber",
        "flipkart",
        "swiggy",
        "zomato",
        "razorpay",
        "phonepe",
        "cred",
        "meesho",
        "redrob"
    }

    CONSULTING = {
        "tcs",
        "infosys",
        "wipro",
        "accenture",
        "cognizant",
        "capgemini",
        "hcl",
        "tech mahindra"
    }

    # ------------------------------------------------------

    def build(self, candidate: Candidate) -> CandidateFeatures:

        skills = {
            skill.name.lower()
            for skill in candidate.skills
        }

        durations = [
            job.duration_months
            for job in candidate.career_history
        ]

        avg_duration = (
            sum(durations) / len(durations)
            if durations else 0
        )

        product_score = self._product_company_score(candidate)

        consulting_score = self._consulting_score(candidate)

        signals = candidate.redrob_signals

        return CandidateFeatures(

            years_of_experience=candidate.profile.years_of_experience,

            number_of_jobs=len(candidate.career_history),

            average_job_duration=avg_duration,

            total_skills=len(skills),

            python=int("python" in skills),

            llm=int(
                any(
                    x in skills
                    for x in [
                        "llm",
                        "gpt",
                        "transformers",
                        "bert"
                    ]
                )
            ),

            retrieval=int(
                any(
                    x in skills
                    for x in [
                        "retrieval",
                        "rag",
                        "bm25",
                        "faiss"
                    ]
                )
            ),

            ranking=int(
                any(
                    x in skills
                    for x in [
                        "ranking",
                        "recommendation"
                    ]
                )
            ),

            vector_database=int(
                any(
                    x in skills
                    for x in [
                        "pinecone",
                        "milvus",
                        "weaviate",
                        "qdrant",
                        "faiss"
                    ]
                )
            ),

            education_count=len(candidate.education),

            profile_completion=signals.profile_completeness_score,

            recruiter_response_rate=signals.recruiter_response_rate,

            github_activity=signals.github_activity_score,

            profile_views=signals.profile_views_received_30d,

            notice_period=signals.notice_period_days,

            product_company_score=product_score,

            consulting_score=consulting_score,

            open_to_work=signals.open_to_work_flag,

            willing_to_relocate=signals.willing_to_relocate
        )

    # ------------------------------------------------------

    def _product_company_score(self, candidate):

        score = 0

        for job in candidate.career_history:

            company = job.company.lower()

            if company in self.PRODUCT_COMPANIES:
                score += 1

        return score

    # ------------------------------------------------------

    def _consulting_score(self, candidate):

        score = 0

        for job in candidate.career_history:

            company = job.company.lower()

            if company in self.CONSULTING:
                score += 1

        return score