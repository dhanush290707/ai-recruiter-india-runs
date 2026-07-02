"""
=========================================================
Reason Generator
=========================================================

Generates short reasoning for the submission CSV.

Author: Team DAGR
"""

from models.candidate_model import Candidate


class ReasonGenerator:

    def __init__(self):
        pass

    # ---------------------------------------------------------

    def generate(self, candidate: Candidate) -> str:

        parts = []

        # -------------------------------------------------
        # Current / Most Recent Role
        # -------------------------------------------------

        if candidate.career_history:
            latest_job = max(
                candidate.career_history,
                key=lambda x: x.start_date
            )

            parts.append(latest_job.title)

        # -------------------------------------------------
        # Experience
        # -------------------------------------------------

        years = candidate.profile.years_of_experience

        parts.append(f"{years:.1f} yrs")

        # -------------------------------------------------
        # Profile Completion
        # -------------------------------------------------

        completion = candidate.redrob_signals.profile_completeness_score

        parts.append(f"{int(completion)}% profile")

        # -------------------------------------------------
        # Important Skills
        # -------------------------------------------------

        skills = {
            skill.name.lower()
            for skill in candidate.skills
        }

        priority = [

            ("python", "Python"),
            ("llm", "LLM"),
            ("rag", "RAG"),
            ("retrieval", "Retrieval"),
            ("ranking", "Ranking"),
            ("vector database", "Vector DB"),
            ("faiss", "FAISS"),
            ("pinecone", "Pinecone"),
            ("milvus", "Milvus"),
            ("weaviate", "Weaviate"),

        ]

        count = 0

        for keyword, label in priority:

            if keyword in skills:
                parts.append(label)

                count += 1

            if count == 3:
                break

        # -------------------------------------------------
        # GitHub
        # -------------------------------------------------

        if candidate.redrob_signals.github_activity_score >= 8:
            parts.append("GitHub")

        # -------------------------------------------------
        # Open To Work
        # -------------------------------------------------

        if candidate.redrob_signals.open_to_work_flag:
            parts.append("OpenToWork")

        return "; ".join(parts)