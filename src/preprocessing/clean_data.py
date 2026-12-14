
import pandas as pd
from pathlib import Path

# Chemins
INPUT_PATH = Path("data/raw/bitext_dataset.csv")
OUTPUT_PATH = Path("data/processed/tickets_clean.csv")

# 1. Charger le dataset original
df = pd.read_csv(INPUT_PATH)

print("Dimensions initiales :", df.shape)

# 2. Garder les colonnes utiles
columns = ["instruction", "category", "intent", "response"]
df = df[columns].copy()

# 3. Supprimer les lignes incomplètes
df = df.dropna(subset=columns)

# 4. Nettoyer les espaces
for col in columns:
    df[col] = df[col].astype(str).str.strip()

# 5. Supprimer les lignes vides
for col in columns:
    df = df[df[col] != ""]

# 6. Supprimer les doublons complets
df = df.drop_duplicates(subset=columns)

# 7. Réinitialiser les index
df = df.reset_index(drop=True)

# 8. Créer le dossier de sortie si nécessaire
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# 9. Enregistrer le dataset nettoyé
df.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")

# 10. Résumé
print("\n===== RÉSULTAT DU NETTOYAGE =====")
print("Dimensions finales :", df.shape)
print("Valeurs manquantes :", df.isnull().sum().sum())
print("Doublons complets :", df.duplicated().sum())
print("Fichier enregistré :", OUTPUT_PATH)
print("\nRépartition des catégories :")
print(df["category"].value_counts())
print("\nRépartition des intentions :")
print(df["intent"].value_counts())
