# Prévision de la consommation énergétique des bâtiments

Projet académique de machine learning autour des séries de consommation du **Building Data Genome Project 2**. L’objectif est de préparer les données d’un bâtiment, comparer plusieurs modèles de régression et analyser leurs erreurs sur un jeu de test.

## Démarche

1. Explorer les métadonnées et les séries horaires de consommation.
2. Nettoyer les valeurs manquantes et construire des variables temporelles.
3. Séparer entraînement et test dans l’ordre chronologique dans le notebook de comparaison.
4. Évaluer une régression linéaire, une forêt aléatoire, XGBoost et un réseau de neurones selon les expériences.
5. Comparer MAE, RMSE, MAPE et R² avant de sélectionner un modèle.

## Résultats conservés dans l’archive du projet

| Modèle | MAE test | RMSE test | R² test |
| --- | ---: | ---: | ---: |
| Régression linéaire | 108,05 | 140,57 | 0,218 |
| Random Forest | **62,84** | **81,49** | **0,737** |
| XGBoost | 71,18 | 93,60 | 0,653 |
| Réseau de neurones | 219,64 | 386,98 | -4,927 |

Ces valeurs proviennent de [`results/building_model_comparison.csv`](results/building_model_comparison.csv). [`results/office_model_comparison.csv`](results/office_model_comparison.csv) correspond à une **autre expérience sur un bâtiment de bureaux** ; ses chiffres ne sont pas directement comparables à ceux du tableau. Les résultats sont des sorties archivées, pas une nouvelle exécution vérifiée sur cette machine.

## Contenu du dépôt

- [`notebooks/01_exploration.ipynb`](notebooks/01_exploration.ipynb) : exploration et première comparaison.
- [`notebooks/02_model_comparison.ipynb`](notebooks/02_model_comparison.ipynb) : exemple ciblé sur un bâtiment de bureaux.
- [`results/`](results/) : tableaux de métriques enregistrés pendant les expériences.

Les sorties intégrées aux notebooks ont été retirées pour garder un dépôt lisible. Les fichiers CSV du jeu de données, les modèles sérialisés et le dossier `venv/` ne sont pas publiés.

## Reproduire les notebooks

1. Télécharger le jeu [Building Data Genome Project 2](https://github.com/buds-lab/building-data-genome-project-2) depuis sa source officielle.
2. Placer `metadata.csv` et `electricity_cleaned.csv` à la racine du projet. Le fichier nettoyé utilisé dans l’expérience provient de l’archive de travail ; si vous repartez des données brutes, une préparation équivalente est nécessaire.
3. Créer un environnement Python, installer les dépendances de `requirements.txt`, puis ouvrir les notebooks depuis `notebooks/`.

Le projet reste exploratoire : les métriques archivées ne constituent pas une validation sur d’autres bâtiments ou périodes. Le code et les résultats sont présentés pour rendre la démarche inspectable.

**Données :** [Building Data Genome Project 2](https://github.com/buds-lab/building-data-genome-project-2), travaux de Clayton Miller et collaborateurs. Les données originales restent chez leurs auteurs.
