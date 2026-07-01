from core.loader import CandidateLoader
from core.feature_engineering import FeatureEngineering
from core.behavior_engine import BehaviorEngine

loader = CandidateLoader()

candidate = loader.load()[0]

features = FeatureEngineering().build(candidate)

engine = BehaviorEngine()

print(engine.score(features))