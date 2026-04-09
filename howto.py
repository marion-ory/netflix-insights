# How to : Dans la peau d'un Data-Analyste
##Mission: Nettoyer le ko et sauver le chiffre d'affaire

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="darkgrid")

# Acte 1: le recupération des données

print("Récupération des données")

# on simule un jeu de données de 500 ventes de téléphone (avec des erreurs)

np.random.seed(42)
marques = ["Apple", "Samsung", "Nokia", "Xiaomi"]
donnees = {
    "Marque ": np.random.choice(marques, 500),
    "Prix_Unitaire ": np.random.normal(800, 300, 500),
    "Quantité_vendues": np.random.randint(1, 20, 500),
    "Notes_client": np.random.normal(4.0, 1.2, 500),
}
df = pd.DataFrame(donnees)
print(df)

# on injecte volontairement des erreurs nan = convention pour dire null
df.loc[10:30, "Notes_client"] = np.nan
df.loc[100:105, "Quantité_vendues"] = np.nan

# Statistiques :
print("Voici a quoi ressemble les 5 premières lignes")
print(df.head())
print("Voici les 5 dernieres lignes")
print(df.tail())

print("Statitiques descriptives: ")
print(df.describe())  # uniquement sur les variables quantitatives

# Acte 2 : Le Nettoyage

print("Detection des Anomalies .. ")
print(f"Lignes avec des valeurs manquantes : \n {df.isna().sum()}\n")

# On transforme les prix négatifs en positifs (absolue)
df["Prix_Unitaire "] = df["Prix_Unitaire "].abs()

# On bloque la note max à 4
df["Notes_client"] = df["Notes_client"].clip(upper=4.0)

# Supprime les lignes sans quantités vendues (avec .copy())
df = df.dropna(subset=["Quantité_vendues"]).copy()

# On remplace les Notes Manquantes par la Moyenne
moyenne_note = df["Notes_client"].mean()
df["Notes_client"] = df["Notes_client"].fillna(moyenne_note)
print("Nettoyage terminé, plus aucunes valeurs manquantes")
print(df.isna().sum())
df["Notes_client"] = df["Notes_client"].abs()
print(df)

# Acte 3 : Transformation: the feature engineering
print("Enrichissement des données")
# La fameuse ligne qui cree le colonne
df["Chiffre_affaires"] = df["Prix_Unitaire "] * df["Quantité_vendues"]
# maintenant on peut l'afficher sans erreur !
print(df[["Marque", "Prix_Unitaire", "Quantité_vendues", "Chiffre_affaires"]].head())

# ================Acte 4 : visualisation et conclusion

print("Generation du rapport business ..")

# on regroupe les données par marque

bilan_marques = (
    df.groupby("Marque")
    .agg({"Chiffre_affaires": "sum", "Notes_client": "mean"})
    .reset_index()
)
# on trie du plus grand au plus petit
bilan_marques = bilan_marques.sort_values(by="Chiffre_affaires", ascending=False)

# Graphique 1 : Le chiffre d'affaires

plt.figure(figsize=(10, 5))
sns.barplot(
    data=bilan_marques,
    x="Marque",
    y="Chiffre_affaires",
    hue="Marque",
    palette="viridis",
    legend=False,
)
plt.title("Chiffre d'affaires total par marque", fontsize=16, fontweight="bold")
plt.ylabel("Revenus")
plt.xlabel("Marque")
plt.show()

# graphique 2: La satisfaction

plt.figure(figsize=(10, 5))
sns.barplot(
    data=bilan_marques,
    x="Marque",
    y="Notes_client",
    hue="Marque",
    palette="magma",
    legend=False,
)
plt.title("Satisfaction client moyenne", fontsize=16, fontweight="bold")
plt.ylabel("Note sur 4")
plt.ylim(0.5)
plt.axhline(
    y=df["Notes_client"].mean(), color="r", linestyle="---", label="Moyenne Globale"
)
plt.legend()
plt.show()
