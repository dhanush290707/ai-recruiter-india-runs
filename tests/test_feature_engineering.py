from core.loader import CandidateLoader
from core.feature_engineering import FeatureEngineering

loader = CandidateLoader()
engine = FeatureEngineering()

candidate = loader.load()[0]

features = engine.build(candidate)

print(features)