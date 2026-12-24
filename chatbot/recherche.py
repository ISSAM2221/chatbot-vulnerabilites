import re

from langchain_core.documents import Document

from indexation import ouvrir_base
from prediction import documents_prediction
from preparation_documents import preparer_documents

# Format d'un identifiant : CVE-2021-27104
MOTIF_CVE = re.compile(r"CVE-\d{4}-\d{4,}", re.IGNORECASE)


def chercher_par_source(sources):
    """Retourne les documents dont la source est dans la liste."""
    return [
        Document(page_content=d["texte"], metadata={"source": d["source"]})
        for d in preparer_documents()
        if d["source"] in sources
    ]


def rechercher(question, k=5):
    """Retourne les documents utiles pour répondre à la question."""
    identifiants = [c.upper() for c in MOTIF_CVE.findall(question)]
    q = question.lower()

    if identifiants:                    # recherche exacte
        documents = chercher_par_source(identifiants)
        if "prédi" in q:
            documents += documents_prediction(identifiants)
        return documents

    if "priorit" in q or "en premier" in q:
        return chercher_par_source(["priorités"])

    if "combien" in q:                  # question de comptage
        return chercher_par_source(["statistiques"])

    return ouvrir_base().similarity_search(question, k=k)   # similarité