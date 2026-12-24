from pathlib import Path
import pandas as pd

# Racine du projet : deux niveaux au-dessus de ce fichier
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "cisa_kev_clean.csv"


def charger_cves():
    """Charge les CVE depuis le fichier CSV."""
    return pd.read_csv(DATA_FILE)


if __name__ == "__main__":
    df = charger_cves()
    print(df.shape)
    print(df.columns.tolist())
    print(df.iloc[0])

    print("\n--- CVE par sévérité ---")
    print(df["severity"].value_counts(dropna=False))

    print("\n--- 5 éditeurs les plus touchés ---")
    print(df["vendor_project"].value_counts().head(5))

    print("\n--- Détail d'une CVE ---")
    print(df[df["cve_id"] == "CVE-2021-27104"].T)