
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw/bitext_dataset.csv")

print("\n===== 1. DISTRIBUTION DES CATÉGORIES =====")
print(df["category"].value_counts().to_string())

print("\n===== 2. DISTRIBUTION DES INTENTIONS =====")
print(df["intent"].value_counts().to_string())

print("\n===== 3. EXEMPLES DE FLAGS =====")
print(df["flags"].value_counts().head(20).to_string())

print("\n===== 4. INSTRUCTIONS RÉPÉTÉES =====")
repeated = df[df.duplicated(subset=["instruction"], keep=False)]
print("Nombre de lignes concernées :", len(repeated))
print(
    repeated.groupby("instruction")["intent"]
    .nunique()
    .value_counts()
    .to_string()
)

print("\n===== 5. ESPACES INUTILES =====")
for col in ["instruction", "category", "intent", "response", "flags"]:
    count = (
        df[col].astype("string")
        .ne(df[col].astype("string").str.strip())
        .sum()
    )
    print(f"{col}: {count} valeurs avec espaces en début ou fin")

print("\n===== 6. VALEURS VIDES APRÈS NETTOYAGE DES ESPACES =====")
for col in df.columns:
    count = df[col].astype("string").str.strip().eq("").sum()
    print(f"{col}: {count}")

print("\nDiagnostic terminé.")
