from core.loader import CandidateLoader
from core.job_parser import JobParser

from core.ranker import Ranker

loader = CandidateLoader()

parser = JobParser()

job = parser.parse()

candidates = loader.load()

ranker = Ranker()

results = ranker.rank(
    candidates,
    job,
    top_k=10
)

for r in results:
    print(r)