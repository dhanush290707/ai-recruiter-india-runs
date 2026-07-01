from core.loader import CandidateLoader
from core.feature_engineering import FeatureEngineering
from core.consistency_engine import ConsistencyEngine

loader = CandidateLoader()

candidate = loader.load()[0]

features = FeatureEngineering().build(candidate)

engine = ConsistencyEngine()

print(engine.score(candidate, features))