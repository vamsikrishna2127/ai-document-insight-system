from transformers import pipeline
from sentence_transformers import SentenceTransformer
from app.config import settings


class ModelRegistry:
    _models = {}

    @classmethod
    def get_summarizer(cls):
        if "summarizer" not in cls._models:
            cls._models["summarizer"] = pipeline(
                "summarization",
                model=settings.SUMMARIZATION_MODEL,
                device=0 if settings.DEVICE == "cuda" else -1
            )
        return cls._models["summarizer"]

    @classmethod
    def get_qa(cls):
        if "qa" not in cls._models:
            cls._models["qa"] = pipeline(
                "question-answering",
                model=settings.QA_MODEL,
                device=0 if settings.DEVICE == "cuda" else -1
            )
        return cls._models["qa"]

    @classmethod
    def get_ner(cls):
        if "ner" not in cls._models:
            cls._models["ner"] = pipeline(
                "ner",
                model=settings.NER_MODEL,
                aggregation_strategy="simple",
                device=0 if settings.DEVICE == "cuda" else -1
            )
        return cls._models["ner"]

    @classmethod
    def get_embedder(cls):
        if "embedder" not in cls._models:
            cls._models["embedder"] = SentenceTransformer(settings.EMBEDDING_MODEL)
        return cls._models["embedder"]