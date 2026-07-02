"""
=========================================================
Reason Generator
=========================================================

Generates short reasoning for the submission CSV.

Author: Team Redrob
"""

from models.candidate_model import Candidate


class ReasonGenerator:

    def __init__(self):
        pass

    # ---------------------------------------------------------

    def generate(self, candidate: Candidate) -> str:

        reasons = []

        # -------------------------------------------------
        # Experience
        # -------------------------------------------------

        years = candidate.profile.years_of_experience

        if years >= 8:
            reasons.append("Senior Engineer")
        elif years >= 4:
            reasons.append("Experienced")
        else:
            reasons.append("Early Career")

        # -------------------------------------------------
        # Skills
        # -------------------------------------------------

        skills = {
            skill.name.lower()
            for skill in candidate.skills
        }

        skill_map = {

            "python": "Python",

            "llm": "LLM",

            "retrieval": "Retrieval",

            "rag": "RAG",

            "ranking": "Ranking",

            "recommendation": "Recommendation",

            "vector database": "Vector DB",

            "faiss": "FAISS",

            "pinecone": "Pinecone",

            "weaviate": "Weaviate",

            "milvus": "Milvus",

            "embeddings": "Embeddings",

        }

        for keyword, label in skill_map.items():

            if keyword in skills:

                reasons.append(label)

        # -------------------------------------------------
        # Product Companies
        # -------------------------------------------------

        product_keywords = [
            "google",
            "amazon",
            "microsoft",
            "meta",
            "netflix",
            "apple",
            "uber",
            "atlassian",
            "swiggy",
            "zomato",
        ]

        for job in candidate.career_history:

            company = job.company.lower()

            if any(k in company for k in product_keywords):
                reasons.append("Product Company")
                break

        # -------------------------------------------------
        # Open to Work
        # -------------------------------------------------

        if candidate.redrob_signals.open_to_work_flag:
            reasons.append("OpenToWork")

        # -------------------------------------------------
        # GitHub
        # -------------------------------------------------

        if candidate.redrob_signals.github_activity_score >= 8:
            reasons.append("GitHub")

        # -------------------------------------------------
        # Remove duplicates
        # -------------------------------------------------

        unique = []

        for item in reasons:
            if item not in unique:
                unique.append(item)

        # Keep only the first 5 reasons
        unique = unique[:5]

        return "; ".join(unique)