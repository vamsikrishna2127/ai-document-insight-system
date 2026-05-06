import os
from typing import Optional
import docx
import PyPDF2


class DocumentLoader:

    @staticmethod
    def load(file_path: str) -> str:
        if not os.path.exists(file_path):
            raise FileNotFoundError("File does not exist.")

        ext = file_path.split(".")[-1].lower()

        if ext == "txt":
            return DocumentLoader._load_txt(file_path)
        elif ext == "pdf":
            return DocumentLoader._load_pdf(file_path)
        elif ext == "docx":
            return DocumentLoader._load_docx(file_path)
        else:
            raise ValueError("Unsupported file format.")

    @staticmethod
    def _load_txt(path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def _load_pdf(path: str) -> str:
        text = ""
        try:
            with open(path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() or ""
        except Exception as e:
            raise RuntimeError(f"PDF parsing failed: {str(e)}")
        return text

    @staticmethod
    def _load_docx(path: str) -> str:
        try:
            doc = docx.Document(path)
            return "\n".join([p.text for p in doc.paragraphs])
        except Exception as e:
            raise RuntimeError(f"DOCX parsing failed: {str(e)}")