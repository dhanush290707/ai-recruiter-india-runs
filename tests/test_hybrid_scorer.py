from core.loader import CandidateLoader
from core.job_parser import JobParser

from core.hybrid_scorer import HybridScorer

loader = CandidateLoader()

parser = JobParser()

job = parser.parse()

candidate = loader.load()[0]

engine = HybridScorer()

print(engine.score(candidate, job))