from dataclasses import dataclass, field
from typing import List


@dataclass
class JobRequirements:
    title: str
    company: str

    required_experience_min: int
    required_experience_max: int

    required_skills: List[str] = field(default_factory=list)

    preferred_skills: List[str] = field(default_factory=list)

    must_have: List[str] = field(default_factory=list)

    negative_signals: List[str] = field(default_factory=list)

    preferred_locations: List[str] = field(default_factory=list)

    preferred_work_mode: str = ""

    employment_type: str = ""

    description: str = ""