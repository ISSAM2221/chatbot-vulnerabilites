import sys

from langchain_core.documents import Document

from chargement_donnees import ROOT, charger_cves

sys.path.append(str(ROOT))          # pour trouver triage_api.py
from triage_api import predire


def documents_prediction(identifiants):
    """Prédictions des modèles de l'équipe pour les CVE demandées."""
    df = charger_cves()
    documents = []
    for _, r in df[df["cve_id"].isin(identifiants)].iterrows():
        p = predire(f"{r['vulnerability_name']}. {r['short_description']}")
        texte = (
            f"Prédiction des modèles (estimation) pour {r['cve_id']} :\n"
            f"Probabilité d'être critique : {p['gravite']['proba_critical']} "
            f"(seuil {p['gravite']['seuil']})\n"
            f"Vecteur prédit : {p['vecteur']['vecteur']}\n"
            f"Famille de faiblesse prédite : {p['famille_cwe']['famille']}"
        )
        documents.append(Document(page_content=texte,
                                  metadata={"source": f"prédiction {r['cve_id']}"}))
    return documents