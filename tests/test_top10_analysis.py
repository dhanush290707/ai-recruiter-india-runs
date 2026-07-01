from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.hybrid_scorer import HybridScorer
from core.feature_engineering import FeatureEngineering
from core.explanation_engine import ExplanationEngine
from core.ranker import Ranker

loader = CandidateLoader()
parser = JobParser()

print("Loading candidates...")
candidates = loader.load()

print("Parsing JD...")
job = parser.parse()

ranker = Ranker()

print("Ranking...")
results = ranker.rank(
    candidates[:100],      # Keep 100 for now
    job,
    top_k=10
)

feature_engine = FeatureEngineering()
hybrid = HybridScorer()
explainer = ExplanationEngine()

print("\n" + "=" * 90)

for i, result in enumerate(results, start=1):

    candidate = next(
        c for c in candidates
        if c.candidate_id == result["candidate_id"]
    )

    features = feature_engine.build(candidate)

    explanation = explainer.generate(
        candidate,
        features,
        result,
        job
    )

    print(f"\nRANK #{i}")
    print("=" * 90)

    print("Candidate :", candidate.candidate_id)

    print("Semantic  :", result["semantic_score"])
    print("Rule      :", result["rule_score"])
    print("Behavior  :", result["behavior_score"])
    print("Consistency:", result["consistency_score"])
    print("Bonus     :", result["feature_bonus"])
    print("Final     :", result["final_score"])

    print("\nStrengths")
    for s in explanation["strengths"]:
        print("  ✓", s)

    print("\nWeaknesses")
    for w in explanation["weaknesses"]:
        print("  •", w)

    print("=" * 90)