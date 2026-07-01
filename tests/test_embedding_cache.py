from core.loader import CandidateLoader
from core.job_parser import JobParser
from core.semantic_engine import SemanticEngine
from core.embedding_cache import EmbeddingCache

loader = CandidateLoader()
parser = JobParser()

candidate = loader.load()[0]
job = parser.parse()

semantic = SemanticEngine()
cache = EmbeddingCache()

candidate_text = semantic.build_candidate_text(candidate)
job_text = semantic.build_job_text(job)

candidate_embedding = cache.encode_candidate(
    candidate.candidate_id,
    candidate_text
)

job_embedding = cache.encode_job(job_text)

score = cache.similarity(
    candidate_embedding,
    job_embedding
)

print(score)