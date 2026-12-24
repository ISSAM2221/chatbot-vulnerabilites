import pandas as pd

from chargement_donnees import ROOT, charger_cves

TRADUCTIONS = {
    "CRITICAL": "CRITIQUE", "HIGH": "ÉLEVÉE", "MEDIUM": "MOYENNE", "LOW": "FAIBLE",
    "NETWORK": "RÉSEAU", "ADJACENT_NETWORK": "RÉSEAU ADJACENT",
    "LOCAL": "LOCAL", "PHYSICAL": "PHYSIQUE",
}

ACTIONS_FR = {
    "Apply updates per vendor instructions.":
        "Appliquer les mises à jour selon les instructions de l'éditeur.",
}


def valeur(x):
    """Remplace une valeur manquante par un texte clair."""
    return "non renseigné" if pd.isna(x) else x


def francais(x):
    """Traduit une sévérité ou un vecteur."""
    return TRADUCTIONS.get(x, valeur(x))


def texte_cve(r):
    """Transforme une ligne du CSV en fiche texte."""
    return (
        f"Identifiant : {r['cve_id']}\n"
        f"Éditeur : {r['vendor_project']} | Produit : {r['product']}\n"
        f"Description : {r['short_description']}\n"
        f"Sévérité : {francais(r['severity'])} | CVSS : {valeur(r['cvss'])}\n"
        f"Vecteur d'attaque : {francais(r['vector'])}\n"
        f"Type de faiblesse : {valeur(r['cwe_main'])}\n"
        f"Action recommandée : {ACTIONS_FR.get(r['required_action'], valeur(r['required_action']))}\n"
    )


def documents_projet():
    """Statistiques, fiches des modèles et CVE prioritaires."""
    df = charger_cves()

    # 1. Statistiques
    severites = df["severity"].map(francais).value_counts().to_dict()
    stats = (
        f"Statistiques : {len(df)} CVE au total.\n"
        f"Nombre par sévérité : {severites}\n"
        f"Éditeurs les plus touchés : {df['vendor_project'].value_counts().head(10).to_dict()}"
    )
    documents = [{"texte": stats, "source": "statistiques"}]

    # 2. Fiches des modèles de l'équipe
    for f in sorted((ROOT / "fiches_modeles").glob("*.md")):
        documents.append({"texte": f.read_text(encoding="utf-8"), "source": f.name})

    # 3. CVE prioritaires (règle provisoire)
    top = df.sort_values(["cvss", "date_added"], ascending=False).head(10)
    lignes = [
        f"{r['cve_id']} : {r['vendor_project']} {r['product']}, CVSS {r['cvss']}"
        for _, r in top.iterrows()
    ]
    priorites = (
        "CVE prioritaires (règle provisoire : CVSS le plus élevé, puis ajout "
        "le plus récent au catalogue KEV) :\n" + "\n".join(lignes)
    )
    documents.append({"texte": priorites, "source": "priorités"})

    return documents


def preparer_documents():
    """Retourne une liste de documents : un texte et sa source."""
    df = charger_cves()
    return [
        {"texte": texte_cve(r), "source": r["cve_id"]}
        for _, r in df.iterrows()
    ] + documents_projet()


if __name__ == "__main__":
    documents = preparer_documents()
    print(len(documents), "documents")
    print(documents[0]["texte"])
    print(documents[-1]["texte"])
