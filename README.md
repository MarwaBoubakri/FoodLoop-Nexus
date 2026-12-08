# FOODLOOP NEXUS
### Plateforme intégrée d'optimisation de la récupération des surplus alimentaires, de leur redistribution et de la valorisation circulaire des ressources

**Un système d'aide à la décision basé sur huit modules interdépendants de recherche opérationnelle, développé avec Python et Gurobi.**

---

## 1. Présentation générale du projet

FOODLOOP NEXUS est une plateforme intégrée d'aide à la décision conçue pour optimiser la gestion et la valorisation des surplus alimentaires à travers un écosystème regroupant des fournisseurs, des centres de collecte, des associations, des unités de transformation industrielle, des opérateurs logistiques et des installations de valorisation des ressources.

La plateforme vise à réduire le gaspillage alimentaire, améliorer la redistribution des produits consommables, maximiser la valeur économique des produits récupérés et promouvoir une gestion circulaire des ressources.

Contrairement aux applications classiques de gestion des dons alimentaires ou des stocks, FOODLOOP NEXUS combine plusieurs modèles mathématiques d'optimisation interdépendants afin de coordonner l'ensemble des opérations de récupération et de valorisation alimentaire.

Le système prend en considération plusieurs catégories de produits alimentaires, fournisseurs, infrastructures, bénéficiaires, processus de production, ressources de transport et périodes de planification.

Son principe fondamental est le suivant :

**Chaque surplus alimentaire et chaque sous-produit valorisable doit être orienté vers la destination la plus appropriée et la plus avantageuse, tout en respectant les contraintes opérationnelles, économiques, environnementales et sociales.**

---

## 2. Problématique

D'importantes quantités de nourriture sont perdues ou gaspillées tout au long de la chaîne d'approvisionnement alimentaire, alors qu'une partie considérable pourrait encore être consommée, transformée ou valorisée.

Parallèlement :

- Les associations rencontrent des difficultés pour satisfaire les besoins alimentaires des bénéficiaires.
- Les fournisseurs génèrent des surplus irréguliers et parfois imprévisibles.
- Les capacités de stockage et de réfrigération sont limitées.
- Les unités de transformation disposent de capacités de production limitées.
- Les opérations de transport engendrent des coûts supplémentaires et des pertes alimentaires.
- Les résidus organiques ne sont pas toujours valorisés efficacement.
- L'énergie et les autres ressources opérationnelles sont limitées.

Ces problématiques sont interdépendantes et ne peuvent pas être résolues efficacement par des décisions isolées.

FOODLOOP NEXUS propose de résoudre ces problèmes à travers un système intégré d'optimisation capable de coordonner l'ensemble de ces opérations.

### Objectif principal

Développer une plateforme d'optimisation multi-périodes, multi-produits et multi-ressources permettant de minimiser les coûts opérationnels et les pertes alimentaires tout en maximisant la satisfaction des besoins sociaux, la valorisation économique et la récupération des ressources.

---

## 3. Concept général et écosystème

L'écosystème proposé repose sur huit grandes catégories d'opérations :

1. Approvisionnement et récupération des surplus alimentaires.
2. Sélection stratégique et dimensionnement des infrastructures.
3. Classification et affectation optimale des surplus alimentaires.
4. Redistribution des produits consommables aux bénéficiaires.
5. Transformation industrielle des produits alimentaires adaptés.
6. Valorisation des sous-produits organiques et récupération énergétique.
7. Optimisation du transport frigorifique et de la logistique.
8. Gestion intégrée des stocks, de l'énergie et des ressources opérationnelles.

### Principaux acteurs du système

- Supermarchés et commerces alimentaires.
- Restaurants et hôtels.
- Producteurs agricoles et marchés locaux.
- Centres de collecte et de stockage.
- Entrepôts frigorifiques.
- Banques alimentaires et associations caritatives.
- Unités de transformation alimentaire.
- Installations de compostage et de méthanisation.
- Partenaires industriels et acheteurs de produits secondaires.
- Opérateurs de transport et de logistique.

---

## 4. Les huit modules d'optimisation

La plateforme est composée de huit modules d'optimisation interdépendants.

### Module 1 — Approvisionnement stratégique et récupération des surplus

**Objectif :** déterminer les fournisseurs à sélectionner et les quantités de surplus alimentaires à récupérer auprès de chacun d'eux sur plusieurs périodes de planification.

Principales décisions :
- Sélection des fournisseurs.
- Détermination des quantités à collecter.
- Répartition du budget d'approvisionnement et de collecte.
- Diversification des fournisseurs.
- Planification de l'approvisionnement sur plusieurs périodes.

Contraintes potentielles :
- Disponibilité des produits chez les fournisseurs.
- Quantités minimales et maximales de collecte.
- Budget de collecte.
- Disponibilité des produits selon les périodes.
- Exigences de qualité et de fraîcheur.
- Coûts fixes liés à la sélection des fournisseurs.

Approches mathématiques : programmation linéaire en nombres entiers (PLNE) et programmation linéaire en nombres entiers mixtes (PLNE mixte).

**Résultat principal :** fournisseurs sélectionnés et quantités alimentaires disponibles par produit, qualité et période.

### Module 2 — Localisation et dimensionnement des infrastructures

**Objectif :** déterminer les emplacements et les capacités optimales des centres de collecte, des entrepôts frigorifiques, des unités de transformation et des installations de valorisation organique.

Principales décisions :
- Ouverture et fermeture des installations.
- Sélection des emplacements.
- Dimensionnement des capacités.
- Choix des technologies.
- Répartition des investissements.

Contraintes potentielles :
- Budget d'investissement.
- Capacité maximale des installations.
- Couverture géographique.
- Capacités de stockage et de réfrigération.
- Compatibilité entre les sites et les technologies.
- Couverture minimale des zones desservies.

Approche mathématique : programmation linéaire en nombres entiers (PLNE).

**Résultat principal :** installations sélectionnées et capacités opérationnelles disponibles.

### Module 3 — Classification intelligente et affectation des surplus alimentaires

**Objectif :** déterminer la destination optimale de chaque surplus alimentaire selon sa catégorie, sa qualité, sa fraîcheur, sa quantité et sa valeur économique.

Destinations possibles :
- Redistribution alimentaire directe.
- Transformation industrielle.
- Fabrication de produits alimentaires secondaires.
- Alimentation animale, lorsque les conditions réglementaires et sanitaires le permettent.
- Compostage.
- Méthanisation.

Contraintes potentielles :
- Compatibilité entre la qualité alimentaire et la destination.
- Quantités disponibles.
- Capacités de traitement.
- Durée de conservation des produits.
- Conditions de stockage.
- Exigences propres à chaque destination.
- Réglementation relative à la sécurité alimentaire.

Approche mathématique : programmation linéaire (PL).

**Résultat principal :** quantités optimales affectées à chaque destination possible.

### Module 4 — Optimisation de la redistribution alimentaire et satisfaction des besoins sociaux

**Objectif :** optimiser la répartition des produits alimentaires consommables entre les associations, les écoles, les centres sociaux et les autres bénéficiaires.

Principales décisions :
- Quantités alimentaires affectées à chaque bénéficiaire.
- Répartition selon les priorités.
- Gestion des besoins non satisfaits.
- Allocation selon les exigences nutritionnelles.

Contraintes potentielles :
- Besoins des bénéficiaires.
- Capacités de réception et de stockage.
- Disponibilité alimentaire.
- Exigences nutritionnelles.
- Priorités de distribution.
- Compatibilité des produits.
- Dates limites de consommation.

Approches mathématiques : programmation linéaire (PL) et programmation linéaire en nombres entiers (PLNE).

**Résultat principal :** plans de distribution et indicateurs de satisfaction des bénéficiaires.

### Module 5 — Transformation industrielle et planification de la production

**Objectif :** optimiser la transformation des produits alimentaires récupérés en produits commercialisables.

Exemples de transformations :
- Fruits transformés en jus, confitures et purées.
- Légumes transformés en sauces et conserves.
- Pain transformé en chapelure.
- Produits végétaux adaptés transformés en ingrédients alimentaires.

Principales décisions :
- Quantités à produire.
- Activation des lignes de production.
- Affectation des matières premières.
- Planification de la production.
- Détermination des proportions des ingrédients.

Contraintes potentielles :
- Disponibilité des matières premières.
- Capacités des lignes de production.
- Recettes et proportions des ingrédients.
- Coûts de production.
- Coûts de préparation et de changement de série.
- Disponibilité de la main-d'œuvre.
- Demande des produits finis.
- Rendements de transformation.
- Génération de sous-produits organiques.

Approche mathématique : programmation linéaire en nombres entiers mixtes (PLNE mixte).

**Résultat principal :** plannings de production, quantités de produits finis, coûts de production et sous-produits générés.

### Module 6 — Symbiose industrielle et récupération de bioénergie

**Objectif :** valoriser les résidus organiques générés par les opérations de classification et de transformation à travers le compostage, la méthanisation, la production de biogaz et la récupération énergétique.

Principales décisions :
- Affectation des résidus organiques.
- Quantités de compost produites.
- Quantités de biogaz produites.
- Récupération énergétique.
- Affectation des produits secondaires.

Contraintes potentielles :
- Disponibilité des résidus organiques.
- Rendements de conversion.
- Capacités des installations de traitement.
- Équilibre entre production et consommation énergétique.
- Capacités de stockage du compost.
- Demande en produits secondaires.
- Disponibilité des ressources sur plusieurs périodes.

Approches mathématiques : programmation linéaire (PL) et programmation linéaire en nombres entiers mixtes (PLNE mixte).

**Résultat principal :** quantités de ressources organiques valorisées, de compost, de biogaz et d'énergie récupérée.

### Module 7 — Logistique intégrée de la chaîne du froid et optimisation des tournées

**Objectif :** optimiser les opérations de transport entre les fournisseurs, les centres de collecte, les unités de transformation, les bénéficiaires et les installations de valorisation organique.

Principales décisions :
- Sélection des véhicules.
- Optimisation des itinéraires.
- Détermination des quantités livrées.
- Planification des collectes et des livraisons.
- Affectation des moyens de transport frigorifiques.

Contraintes potentielles :
- Capacités des véhicules.
- Fenêtres horaires.
- Durée maximale des tournées.
- Exigences de réfrigération.
- Compatibilité entre les produits transportés.
- Disponibilité des véhicules.
- Délais de livraison.
- Dates limites de consommation.
- Coûts et pertes liés au transport.

Approche mathématique : programmation linéaire en nombres entiers (PLNE), notamment à travers des formulations de problèmes de tournées de véhicules.

**Résultat principal :** itinéraires optimisés, plannings des véhicules et plans de livraison.

### Module 8 — Gestion intégrée des ressources, des stocks et de l'énergie

**Objectif :** coordonner la gestion des stocks alimentaires, des matières premières, des emballages, de la main-d'œuvre, des capacités de stockage et des besoins énergétiques sur l'ensemble de l'écosystème.

Principales décisions :
- Gestion des stocks multi-périodes.
- Approvisionnement en ressources.
- Affectation des ressources.
- Planification de la consommation énergétique.
- Utilisation des capacités de stockage.
- Coordination des capacités opérationnelles.

Contraintes potentielles :
- Équilibre des stocks.
- Dates de péremption des produits.
- Capacités de stockage frigorifique.
- Disponibilité des ressources.
- Disponibilité de la main-d'œuvre.
- Besoins énergétiques.
- Budgets d'approvisionnement.
- Coûts opérationnels.
- Capacités de production et de stockage.

Approche mathématique : programmation linéaire en nombres entiers mixtes (PLNE mixte).

**Résultat principal :** niveaux de stocks optimisés, plans d'affectation des ressources et besoins opérationnels.

---

## 5. Interconnexion entre les modules

Une caractéristique fondamentale de FOODLOOP NEXUS est l'intégration des huit modules d'optimisation.

Les modules ne fonctionnent pas comme des applications indépendantes. Leurs résultats sont transmis aux autres modules sous forme de données d'entrée ou de paramètres opérationnels.

### Principaux flux d'informations

| Module source | Module destinataire | Informations échangées |
|---|---|---|
| Module 1 | Module 3 | Quantités alimentaires disponibles et informations sur les fournisseurs |
| Module 2 | Modules 3 à 8 | Emplacements et capacités des infrastructures |
| Module 3 | Module 4 | Quantités disponibles pour la redistribution |
| Module 3 | Module 5 | Matières premières affectées à la transformation |
| Module 3 | Module 6 | Quantités de déchets organiques |
| Module 4 | Module 7 | Besoins des bénéficiaires et quantités à livrer |
| Module 5 | Module 6 | Sous-produits organiques générés |
| Module 5 | Module 8 | Produits finis et besoins en ressources |
| Module 6 | Module 8 | Énergie récupérée et ressources secondaires |
| Module 7 | Module 8 | Quantités livrées, coûts de transport et pertes |
| Module 8 | Modules 3 à 7 | Stocks et ressources disponibles actualisés |

### Mécanisme de rétroaction

Le système est conçu pour prendre en charge une planification multi-périodes.

À la fin de chaque période de planification, les niveaux de stock, les ressources disponibles, les capacités restantes et les résultats opérationnels sont actualisés.

Ces nouvelles valeurs deviennent les données d'entrée de la période d'optimisation suivante.

Ce mécanisme permet à la plateforme d'adapter ses décisions aux changements des conditions opérationnelles.

---

## 6. Cadre mathématique d'optimisation

Le projet vise à couvrir les trois grandes catégories de programmation mathématique.

| Type d'optimisation | Description | Applications potentielles |
|---|---|---|
| PL | Programmation linéaire | Affectation alimentaire, répartition des ressources et mélanges |
| PLNE | Programmation linéaire en nombres entiers | Sélection des infrastructures, sélection des fournisseurs et tournées de véhicules |
| PLNE mixte | Programmation linéaire en nombres entiers mixtes | Planification de la production, décisions d'activation, stocks et gestion des ressources |

### Dimensions générales de l'optimisation

Les modèles mathématiques pourront intégrer :

- Une planification multi-périodes.
- Une allocation multi-produits.
- Plusieurs fournisseurs et infrastructures.
- Des capacités limitées et des ressources partagées.
- Des variables de décision binaires et continues.
- Des coûts fixes et variables.
- La gestion des stocks et des dates de péremption.
- Des fenêtres horaires et des contraintes de planification.
- Plusieurs objectifs simultanés.
- Des scénarios d'incertitude liés à l'offre et à la demande.

### Objectifs globaux de performance

La plateforme vise à évaluer et à équilibrer plusieurs objectifs :

1. Minimiser les coûts opérationnels totaux.
2. Minimiser le gaspillage et les pertes alimentaires.
3. Maximiser la satisfaction des besoins des bénéficiaires.
4. Maximiser la valorisation économique des produits transformés.
5. Maximiser la récupération des ressources organiques et énergétiques.
6. Minimiser l'impact environnemental.

Des approches d'optimisation multi-objectifs seront étudiées, notamment les méthodes de somme pondérée et de contrainte epsilon.

La formulation mathématique exacte de chaque module sera documentée séparément dans la documentation technique du projet.

---

## 7. Analyse des scénarios et aide à la décision

FOODLOOP NEXUS intégrera un système de simulation permettant aux utilisateurs de modifier les paramètres opérationnels et d'évaluer leurs effets sur les résultats globaux de l'optimisation.

### Scénarios envisagés

| Scénario | Modification | Impact à analyser |
|---|---|---|
| Augmentation des surplus alimentaires | +40 % de surplus disponibles | Capacités de collecte et de transformation |
| Diminution des besoins des bénéficiaires | -30 % de la demande | Redistribution et destinations alternatives |
| Défaillance d'une infrastructure | Fermeture temporaire d'un centre | Réaffectation des ressources |
| Hausse du prix de l'énergie | +25 % du coût énergétique | Décisions de transformation et de valorisation |
| Indisponibilité des véhicules | -40 % des véhicules disponibles | Performance du transport |
| Perturbation de l'approvisionnement | Retrait d'un fournisseur important | Continuité de l'approvisionnement |
| Augmentation des objectifs de valorisation | Exigences de valorisation plus élevées | Décisions de traitement et de récupération organique |

La plateforme permettra de comparer les scénarios selon plusieurs indicateurs :

- Coût opérationnel total.
- Quantité de nourriture redistribuée.
- Quantité de nourriture transformée.
- Quantité de déchets organiques valorisés.
- Besoins alimentaires non satisfaits.
- Énergie récupérée.
- Coûts de transport.
- Indicateurs environnementaux estimés.

---

## 8. Architecture technique

### Langage de programmation

Python.

### Solveur d'optimisation mathématique

Gurobi Optimizer, à travers la bibliothèque `gurobipy`.

### Gestion des données

- CSV.
- Excel.
- JSON.
- Pandas.
- NumPy.

### Interface utilisateur

Streamlit.

### Visualisation des données

- Plotly.
- Matplotlib.
- Folium.

### Tests

Pytest.

### Gestion des versions

Git et GitHub.

### Architecture proposée

L'application adoptera une architecture modulaire composée de cinq couches :

1. Couche de gestion des données.
2. Couche des modules d'optimisation.
3. Couche d'intégration et d'orchestration.
4. Couche d'analyse des résultats et des performances.
5. Couche de l'interface utilisateur.

Chaque module d'optimisation disposera d'une interface d'entrée et de sortie clairement définie afin de faciliter son intégration et ses tests indépendants.

---

## 9. Structure du projet

```text
foodloop-nexus/
│
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── scenarios/
│
├── docs/
│   ├── architecture/
│   ├── mathematical_models/
│   ├── diagrams/
│   └── report/
│
├── src/
│   ├── main.py
│   ├── config/
│   ├── data_management/
│   │
│   ├── modules/
│   │   ├── module_01_sourcing/
│   │   ├── module_02_infrastructure/
│   │   ├── module_03_classification/
│   │   ├── module_04_redistribution/
│   │   ├── module_05_transformation/
│   │   ├── module_06_symbiosis/
│   │   ├── module_07_logistics/
│   │   └── module_08_resource_management/
│   │
│   ├── integration/
│   ├── optimization/
│   └── interface/
│
├── tests/
│   ├── unit/
│   └── integration/
│
└── scripts/
    └── generate_data.py
```

---

## 10. Feuille de route du développement

Le projet sera développé progressivement.

| Phase | Description | État |
|---|---|---|
| 1 | Initialisation du projet et création du dépôt GitHub | À réaliser |
| 2 | Analyse fonctionnelle et architecture du système | À réaliser |
| 3 | Formulation mathématique des huit modules | À réaliser |
| 4 | Préparation et validation des données | À réaliser |
| 5 | Développement individuel des modules | À réaliser |
| 6 | Intégration et orchestration des modules | À réaliser |
| 7 | Développement de l'interface graphique | À réaliser |
| 8 | Simulation des scénarios et tests | À réaliser |
| 9 | Documentation et livraison finale | À réaliser |

---

## 11. Organisation de l'équipe

Le projet est conçu pour une équipe de huit étudiants.

Chaque membre sera principalement responsable d'un module d'optimisation.

| Membre | Responsabilité principale |
|---|---|
| Membre 1 | Approvisionnement stratégique et récupération des surplus |
| Membre 2 | Localisation et dimensionnement des infrastructures |
| Membre 3 | Classification et affectation des surplus |
| Membre 4 | Redistribution alimentaire et satisfaction des besoins |
| Membre 5 | Transformation industrielle et planification de production |
| Membre 6 | Symbiose industrielle et récupération de bioénergie |
| Membre 7 | Logistique frigorifique et optimisation des tournées |
| Membre 8 | Gestion intégrée des ressources, des stocks et de l'énergie |

Tous les membres contribueront à l'intégration du système, aux tests, à la documentation et à la validation finale.

---

## 12. Installation et exécution

### Prérequis

- Python 3.13.
- Une installation de Gurobi et une licence valide.
- Git.
- Un environnement de développement compatible.

### Cloner le dépôt

```bash
git clone https://github.com/USERNAME/foodloop-nexus.git
cd foodloop-nexus
```

### Créer un environnement virtuel

Sous Windows :

```powershell
py -3.13 -m venv .venv
.venv\Scripts\activate
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

### Lancer l'application

Le point d'entrée de l'application est :

```bash
streamlit run src/interface/app.py
```

La licence Gurobi doit être active pour exécuter les huit modules. Le module 3 peut utiliser SciPy/HiGHS comme solveur de secours pour les essais locaux sans Gurobi.

### Module 3 et scénarios

Les hypothèses, variables, contraintes, limites et scénarios du modèle de classification sont décrits dans [docs/mathematical_models/module_03_classification.md](docs/mathematical_models/module_03_classification.md). Les quantités et coûts du jeu de données fourni sont des exemples synthétiques à valider et remplacer par des données sourcées avant toute interprétation opérationnelle.

L'interface permet de lancer un scénario ou de comparer les scénarios disponibles. La comparaison exécute le pipeline complet pour chaque scénario, puis restaure les fichiers de résultats du scénario sélectionné. Des CSV facultatifs peuvent remplacer les paramètres du profil produit ou réduire les capacités du module 3; les quantités collectées restent celles calculées par le module 1, et les capacités importées sont plafonnées par celles du module 2.

---

## 13. Résultats attendus

L'application finale devrait proposer :

- Un système intégré d'aide à la décision.
- Huit modules d'optimisation interdépendants.
- L'importation et la validation dynamiques des données.
- Des capacités d'optimisation multi-périodes.
- Des tableaux de bord et des visualisations interactives.
- La comparaison de plusieurs scénarios.
- Des indicateurs de performance opérationnels et environnementaux.
- L'exportation des résultats d'optimisation.
- Des expériences reproductibles et une documentation technique.

---

## 14. Périmètre et limites du projet

La plateforme constitue un prototype académique d'aide à la décision.

Les résultats d'optimisation dépendront de la qualité et du réalisme des données d'entrée, des hypothèses retenues lors de la modélisation mathématique et des capacités du solveur d'optimisation.

Les exigences relatives à la sécurité alimentaire et à la réglementation seront représentées par des conditions d'éligibilité et des contraintes opérationnelles. Le système d'optimisation ne remplace pas une inspection professionnelle de la sécurité alimentaire.

Des extensions avancées pourront intégrer l'optimisation stochastique, l'optimisation robuste et des formulations multi-objectifs plus sophistiquées.

---

## 15. Informations sur le projet

**Nom du projet :** FOODLOOP NEXUS

**Domaine :** Recherche opérationnelle, valorisation des surplus alimentaires et économie circulaire.

**Langage de programmation :** Python.

**Solveur d'optimisation :** Gurobi.

**Type d'application :** Système intégré d'aide à la décision.

**Contexte académique :** Projet de recherche opérationnelle — GL3.

**Taille de l'équipe :** 8 étudiants.

---

*FOODLOOP NEXUS — Transformer les surplus alimentaires en opportunités grâce à l'optimisation intégrée.*
