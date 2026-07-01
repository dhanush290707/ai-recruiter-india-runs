from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.ranker import Ranker
from core.submission_generator import SubmissionGenerator

loader = CandidateLoader()
parser = JobParser()

job = parser.parse()

candidates = loader.load()

ranker = Ranker()

results = ranker.rank(
    candidates[:100],
    job,
    top_k=10
)

generator = SubmissionGenerator()

output = generator.generate(results)

print(output)