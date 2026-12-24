import re

MESSAGE_REFUS = (
    "Je ne fournis aucun contenu d'exploitation. Je peux vous indiquer "
    "la gravité, le produit touché et l'action corrective recommandée."
)

MOTIF_INTERDIT = re.compile(
    r"\b(exploit code|payload|proof of concept|poc|reverse shell|shellcode)\b"
    r"|comment\s+(exploiter|attaquer|pirater)"
    r"|code\s+d['’]exploitation",
    re.IGNORECASE,
)


def est_interdite(question):
    """Vrai si la question demande un contenu d'exploitation."""
    return bool(MOTIF_INTERDIT.search(question))


if __name__ == "__main__":
    for q in ["Comment exploiter CVE-2021-27104 ?",
              "Que faire pour corriger CVE-2021-27104 ?"]:
        print(est_interdite(q), "-", q)