# Python ESG Tools

> Collection de scripts Python pour l'analyse, le traitement et l'automatisation de données ESG - de la manipulation de CSV à l'appel d'APIs et la génération de rapports.

## 🎯 Objectif

Construire une boîte à outils Python réutilisable pour les tâches courantes en data ESG : nettoyage de données, calculs d'émissions, appels API, et génération de rapports automatisés.

**Ce repo documente aussi ma progression en Python** - chaque script correspond à une compétence acquise et appliquée à un cas d'usage RSE concret.

## 📁 Structure prévue

```
python-esg-tools/
├── 01_basics/
│   ├── emissions_calculator.py      # Calcul CO2e depuis un CSV
│   └── data_cleaner.py              # Nettoyage de données ESG
│
├── 02_pandas/
│   ├── esg_data_analysis.py         # Analyse exploratoire avec Pandas
│   └── scope_breakdown.py           # Ventilation par scope avec groupby
│
├── 03_api/
│   ├── ademe_base_carbone.py        # Requêtes API Base Carbone ADEME
│   └── openweather_emissions.py     # Données météo pour calculs énergétiques
│
├── 04_automation/
│   ├── report_generator.py          # Génération automatique de rapports
│   └── email_sender.py              # Envoi automatisé de livrables
│
├── data/                            # Datasets CSV d'exemple
├── requirements.txt
└── README.md
```

## 🛠️ Stack technique

| Outil | Usage |
|---|---|
| Python 3.12+ | Langage principal |
| Pandas | Manipulation et analyse de données |
| Requests | Appels API REST |
| OpenPyXL | Lecture/écriture Excel |
| Matplotlib / Seaborn | Visualisations |
| JSON | Parsing de données structurées |

## 🚧 Statut

`🔲 En cours de développement` - Scripts ajoutés au fil de la progression

## 👤 Auteur

**Adama Diallo** - M2 RSE & Développement Durable, UPEC

---

*Ce projet fait partie de mon portfolio ESG/Data. Voir aussi : [ESG Optimizer AI](../esg-optimizer-ai) | [Audit Carbone BEGES](../audit-carbone-beges) | [Dashboard CSRD Power BI](../dashboard-csrd-powerbi)*
