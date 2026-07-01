from core.loader import CandidateLoader

loader = CandidateLoader()

candidates = loader.load()

print(f"Loaded {len(candidates)} candidates.")

print(candidates[0])