from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.rule_engine import RuleEngine

loader = CandidateLoader()
parser = JobParser()
engine = RuleEngine()

candidate = loader.load()[0]
job = parser.parse()

print(engine.score(candidate, job))