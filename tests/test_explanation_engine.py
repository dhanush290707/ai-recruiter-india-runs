from core.loader import CandidateLoader
from core.job_parser import JobParser

from core.feature_engineering import FeatureEngineering
from core.hybrid_scorer import HybridScorer
from core.explanation_engine import ExplanationEngine

loader = CandidateLoader()
parser = JobParser()

candidate = loader.load()[0]
job = parser.parse()

features = FeatureEngineering().build(candidate)

scores = HybridScorer().score(candidate, job)

engine = ExplanationEngine()

result = engine.generate(
    candidate,
    features,
    scores,
    job
)

print(result)