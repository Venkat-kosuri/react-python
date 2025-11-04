import os
from typing import List


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# Prefer new OpenAI SDK if available; gracefully fall back to legacy/none
HAVE_OPENAI_NEW = False
HAVE_OPENAI_LEGACY = False

try:
    from openai import OpenAI  # type: ignore
    _client = OpenAI()
    HAVE_OPENAI_NEW = bool(OPENAI_API_KEY)
except Exception:
    try:
        import openai  # type: ignore
        openai.api_key = OPENAI_API_KEY
        HAVE_OPENAI_LEGACY = bool(OPENAI_API_KEY)
    except Exception:
        pass


def embed_texts(texts: List[str], model: str = "text-embedding-3-large") -> List[List[float]]:
    """Compute embeddings for texts, with safe offline fallback.

    Production usage should rely on a real embeddings model. The fallback is
    for demo/testing environments without API keys.
    """
    if texts is None or len(texts) == 0:
        return []

    try:
        if HAVE_OPENAI_NEW:
            res = _client.embeddings.create(model=model, input=texts)
            return [d.embedding for d in res.data]
        if HAVE_OPENAI_LEGACY:
            # Legacy SDK path
            res = openai.Embeddings.create(model=model, input=texts)  # type: ignore
            return [r["embedding"] for r in res["data"]]  # type: ignore[index]
    except Exception:
        # Fall through to offline embedding
        pass

    # Fallback: simple character-level hashing embedding (not production-grade)
    out: List[List[float]] = []
    for t in texts:
        vec = [0.0] * 128
        for i, ch in enumerate(t[:256]):
            vec[i % 128] += (ord(ch) % 13)
        out.append(vec)
    return out

