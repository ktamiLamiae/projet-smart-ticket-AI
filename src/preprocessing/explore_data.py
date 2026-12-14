
import pandas as pd
from pathlib import Path

# Chemin du dataset
DATA_PATH = Path("data/raw/bitext_dataset.csv")

# Chargement
df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("1. DIMENSIONS DU DATASET")
print("=" * 60)
print(f"Nombre de lignes : {df.shape[0]}")
print(f"Nombre de colonnes : {df.shape[1]}")

print("\n2. NOMS DES COLONNES")
print(df.columns.tolist())

print("\n3. TYPES DES COLONNES")
print(df.dtypes)

print("\n4. VALEURS MANQUANTES")
print(df.isnull().sum())

print("\n5. NOMBRE DE DOUBLONS")
print(df.duplicated().sum())

print("\n6. EXEMPLES DE DONNÉES")
print(df.head(5).to_string())

print("\n7. STATISTIQUES DES COLONNES CATÉGORIELLES")
for column in df.select_dtypes(include="object").columns:
    print(f"\n--- {column} ---")
    print(f"Valeurs uniques : {df[column].nunique()}")
    print(df[column].value_counts().head(10))

print("\n8. LONGUEUR DES TEXTES")
for column in df.select_dtypes(include="object").columns:
    lengths = df[column].dropna().astype(str).str.len()
    print(
        f"{column}: moyenne = {lengths.mean():.1f}, "
        f"minimum = {lengths.min()}, maximum = {lengths.max()}"
    )

print("\nExploration terminée.")
