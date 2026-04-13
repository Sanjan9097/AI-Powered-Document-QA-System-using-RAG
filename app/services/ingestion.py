from PyPDF2 import PdfReader
from app.services.chunking import chunk_text
from app.services.embedding import get_embedding
from app.services.vector_store import store_embeddings

def extract_text(file):
    if file.filename.endswith(".pdf"):
        reader=PdfReader(file.file)
        text=""
        for page in reader.pages:
            text+=page.extract_text() or ""
        return text
    elif file.filename.endswith(".txt"):
        return file.file.read().decode("utf-8")
    else:
        raise ValueError("Unsupported file type")

def process_document(file):
    text=extract_text(file)
    chunks=chunk_text(text)
    embeddings=get_embedding(chunks)
    store_embeddings(embeddings,chunks)        