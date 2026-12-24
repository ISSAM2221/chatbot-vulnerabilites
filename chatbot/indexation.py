from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

from preparation_documents import preparer_documents

DB_DIR = str(Path(__file__).resolve().parent / "chroma_db")


def ouvrir_base():
    """Ouvre (ou crée) la base vectorielle."""
    return Chroma(
        collection_name="projet",
        persist_directory=DB_DIR,
        embedding_function=OllamaEmbeddings(model="bge-m3"),
    )


def indexer():
    """Reconstruit l'index à partir des documents."""
    base = ouvrir_base()
    base.reset_collection()   # évite les doublons si on relance
    documents = [
        Document(page_content=d["texte"], metadata={"source": d["source"]})
        for d in preparer_documents()
    ]
    for i in range(0, len(documents), 64):   # par paquets de 64
        base.add_documents(documents[i:i + 64])
        print(min(i + 64, len(documents)), "/", len(documents))


if __name__ == "__main__":
    indexer()