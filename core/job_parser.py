"""
=========================================================
Job Description Parser
=========================================================

Reads the job description DOCX and extracts structured
requirements for the ranking engine.

Author: Team Redrob
"""

import re
from docx import Document

from config import JOB_DESCRIPTION_FILE
from models.job_model import JobRequirements
from utils.logger import get_logger

logger = get_logger(__name__)


class JobParser:

    def __init__(self, file_path=JOB_DESCRIPTION_FILE):
        self.file_path = file_path

    def parse(self) -> JobRequirements:

        logger.info(f"Reading Job Description: {self.file_path}")

        doc = Document(self.file_path)

        text = "\n".join(
            paragraph.text.strip()
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        title = self._extract_title(text)
        company = self._extract_company(text)
        exp_min, exp_max = self._extract_experience(text)
        locations = self._extract_locations(text)
        work_mode = self._extract_work_mode(text)
        employment_type = self._extract_employment_type(text)

        required_skills = self._extract_required_skills(text)
        preferred_skills = self._extract_preferred_skills(text)
        must_have = self._extract_must_have(text)
        negative_signals = self._extract_negative_signals(text)

        logger.info("Job description parsed successfully.")

        return JobRequirements(
            title=title,
            company=company,
            required_experience_min=exp_min,
            required_experience_max=exp_max,
            required_skills=required_skills,
            preferred_skills=preferred_skills,
            must_have=must_have,
            negative_signals=negative_signals,
            preferred_locations=locations,
            preferred_work_mode=work_mode,
            employment_type=employment_type,
            description=text,
        )

    def _extract_title(self, text):

        match = re.search(r"Job Description:\s*(.+)", text)

        if match:
            return match.group(1).strip()

        return ""

    def _extract_company(self, text):

        match = re.search(r"Company:\s*(.+)", text)

        if match:
            return match.group(1).strip()

        return ""

    def _extract_experience(self, text):

        match = re.search(r"Experience Required:\s*(\d+)\s*[-–]\s*(\d+)", text)

        if match:
            return int(match.group(1)), int(match.group(2))

        return 0, 100

    def _extract_locations(self, text):

        locations = []

        for city in [
            "Pune",
            "Noida",
            "Mumbai",
            "Hyderabad",
            "Delhi",
            "Bangalore",
            "Chennai",
        ]:

            if city.lower() in text.lower():
                locations.append(city)

        return locations

    def _extract_work_mode(self, text):

        if "hybrid" in text.lower():
            return "Hybrid"

        if "remote" in text.lower():
            return "Remote"

        if "onsite" in text.lower():
            return "Onsite"

        return ""

    def _extract_employment_type(self, text):

        if "full-time" in text.lower():
            return "Full-time"

        return ""

    def _extract_required_skills(self, text):

        skills = [
            "Python",
            "Embeddings",
            "LLM",
            "Retrieval",
            "Ranking",
            "Vector Database",
            "Pinecone",
            "Weaviate",
            "Milvus",
            "Qdrant",
            "OpenSearch",
            "Elasticsearch",
            "FAISS",
            "Sentence Transformers",
            "Recommendation Systems",
            "Evaluation",
        ]

        return [
            skill
            for skill in skills
            if skill.lower() in text.lower()
        ]

    def _extract_preferred_skills(self, text):

        preferred = [
            "LoRA",
            "QLoRA",
            "PEFT",
            "Learning-to-Rank",
            "Marketplace",
            "Distributed Systems",
            "HR Tech",
            "Open Source",
        ]

        return [
            skill
            for skill in preferred
            if skill.lower() in text.lower()
        ]

    def _extract_must_have(self, text):

        must_have = [
            "Production ML",
            "Ranking Systems",
            "Retrieval Systems",
            "Product Company Experience",
        ]

        return must_have

    def _extract_negative_signals(self, text):

        return [
            "Research Only",
            "Consulting Only",
            "Marketing",
            "Computer Vision Only",
            "Speech Only",
            "Robotics Only",
        ]