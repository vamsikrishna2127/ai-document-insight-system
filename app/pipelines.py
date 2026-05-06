from typing import List, Dict, Any
import numpy as np
from app.models import ModelRegistry


def summarize(chunks: List[str]) -> str:
    summarizer = ModelRegistry.get_summarizer()
    summaries: List[str] = []

    for chunk in chunks:
        if not chunk.strip():
            continue

        try:
            result = summarizer(
                chunk,
                max_length=120,
                min_length=20,
                do_sample=False,
                truncation=True,
            )
            summaries.append(result[0]["summary_text"])
        except Exception as exc:
            summaries.append(f"[Summary failed for one chunk: {exc}]")

    return " ".join(summaries) if summaries else "No summary generated."


def run_ner(text: str):
    ner = ModelRegistry.get_ner()
    return ner(text)

def run_ner(text: str):
    ner = ModelRegistry.get_ner()
    results = ner(text[:2000])

    cleaned = []
    for item in results:
        score = float(item.get("score", 0))
        word = item.get("word", "")

        if score < 0.85:
            continue
        if word.startswith("##") or len(word) == 1:
            continue

        cleaned.append({
            "entity_group": item.get("entity_group"),
            "word": word,
            "score": score,
            "start": item.get("start"),
            "end": item.get("end"),
        })

    return cleaned

def answer_question(question: str, context: str) -> Dict[str, Any]:
    if not question.strip():
        return {"answer": "No question provided."}

    qa = ModelRegistry.get_qa()
    return qa(
        question=question,
        context=context[:3000],
        truncation=True,
    )


def semantic_similarity(query: str, corpus: List[str]) -> List[float]:
    if not query.strip() or not corpus:
        return []

    embedder = ModelRegistry.get_embedder()

    query_vec = embedder.encode([query], normalize_embeddings=True)[0]
    corpus_vecs = embedder.encode(corpus, normalize_embeddings=True)

    scores = np.dot(corpus_vecs, query_vec)

    return [float(score) for score in scores]