from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.hybrid_scorer import HybridScorer

loader = CandidateLoader()
parser = JobParser()

candidate = loader.load()[0]
job = parser.parse()

engine = HybridScorer()

result = engine.score(candidate, job)

print(result)