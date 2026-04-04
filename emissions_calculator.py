import pandas as pd

# Lire le fichier CSV
df = pd.read_csv("data/emissions_data.csv")

# Voir les 5 premieres lignes
print(df.head())
print(f"\n{len(df)} lignes chargées")

# Calculer les émissions CO2 par poste
df["emissions_kgCO2e"] = df["quantite"] * df["facteur_emission_kgCO2e"]

# Convertir en tonnes 
df["emissions_tCO2e"] = df["emissions_kgCO2e"] / 1000

# Total par scope 
par_scope = df.groupby("scope")["emissions_tCO2e"].sum()
print("\n=== ÉMISSIONS PAR SCOPE (tCO2e) ===")
print(par_scope)
print(f"\nTotal : {par_scope.sum():.1f} tCO2e")

# Top 5 postes émetteurs (toutes années confondues)
top_postes = df.groupby("poste")["emissions_tCO2e"].sum().sort_values(ascending=False).head(5)
print("\n=== TOP 5 POSTES ÉMETTEURS (tCO2e) ===")
print(top_postes)

# Répartition par catégorie
par_categorie = df.groupby("categorie")["emissions_tCO2e"].sum().sort_values(ascending=False)
print("\n=== ÉMISSIONS PAR CATÉGORIE (tCO2e) ===")
print(par_categorie)

# Comparaison 2023 vs 2024
par_annee = df.groupby("annee")["emissions_tCO2e"].sum()
print("\n=== ÉVOLUTION ANNUELLE (tCO2e) ===")
print(par_annee)
evolution = ((par_annee[2024] - par_annee[2023]) / par_annee[2023]) * 100
print(f"Évolution : {evolution:+.1f}%")

# Exporter les résultats dans un fichier Excel avec plusieurs onglets
with pd.ExcelWriter("data/rapport_emissions.xlsx", engine="openpyxl") as writer:
     df.to_excel(writer, sheet_name="Données brutes", index=False)
     par_scope.to_excel(writer, sheet_name="Par scope") 
     top_postes.to_excel(writer, sheet_name="Top postes")
     par_categorie.to_excel(writer, sheet_name="Par catégorie")
     par_annee.to_excel(writer, sheet_name="Par année")

print("\n✅ Rapport exporté : data/rapport_emissions.xlsx")