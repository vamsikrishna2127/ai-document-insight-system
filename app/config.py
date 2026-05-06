from dataclasses import dataclass

@dataclass
class Settings:
    MAX_CHUNK_SIZE: int = 200
    CHUNK_OVERLAP: int = 40

    SUMMARIZATION_MODEL: str = "facebook/bart-large-cnn"
    QA_MODEL: str = "distilbert-base-cased-distilled-squad"
    NER_MODEL: str = "dslim/bert-base-NER"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    DEVICE: str = "cpu"  # change to "cuda" if available


settings = Settings()