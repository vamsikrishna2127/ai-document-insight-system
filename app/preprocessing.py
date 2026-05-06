from typing import List
from app.config import settings


def clean_text(text: str) -> str:
    return " ".join(text.split())


def chunk_text(text: str) -> List[str]:
    words = text.split()
    chunks = []
    step = settings.MAX_CHUNK_SIZE - settings.CHUNK_OVERLAP

    for i in range(0, len(words), step):
        chunk = words[i:i + settings.MAX_CHUNK_SIZE]
        chunks.append(" ".join(chunk))

    return chunks