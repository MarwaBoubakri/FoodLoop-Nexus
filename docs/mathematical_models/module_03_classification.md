# Module 3 — Classification des surplus

## Périmètre

Le module affecte chaque quantité disponible à la redistribution, à la transformation ou à la valorisation organique. Il s'agit d'un programme linéaire continu. Il reçoit les quantités collectées du module 1 et les capacités ouvertes du module 2. Ses affectations alimentent respectivement les modules 4, 5 et 6. La quantité sans destination reste visible sous la destination `unassigned` et n'est pas transmise aux modules aval.

## Ensembles et paramètres

- `P` : produits; `D = {redistribution, transformation, organic}` : destinations.
- `q_p` : quantité disponible du produit `p`.
- `a_pd` : indicateur d'éligibilité du produit `p` à la destination `d`.
- `r_p` : durée de conservation restante, en jours.
- `theta_d` : durée de conservation minimale retenue pour la destination : 2 jours pour redistribution, 0 pour transformation et organique.
- `C_d` : capacité de la destination.
- `d_p` : demande agrégée du module 4 pour le produit `p`.
- `v_pd` : valeur de récupération par unité; `c_pd` : coût de manutention par unité.
- `A`, `K`, `H` : facteurs de scénario appliqués aux disponibilités, capacités et coûts.
- `L` : retard de collecte en jours; pénalité d'une unité non affectée : `0.25` point.

Les champs `quantity`, `value_*`, `handling_cost_*` et les capacités d'exemple sont des hypothèses pédagogiques synthétiques, exprimées par unité de masse (l'unité de l'échantillon est le kg). Elles ne constituent ni des mesures de fournisseurs réels ni une consigne réglementaire. Les drapeaux d'éligibilité doivent être renseignés après contrôle opérationnel et sanitaire.

## Variables de décision

- `x_pd >= 0` : quantité de `p` affectée à `d`.
- `w_p >= 0` : quantité disponible qui demeure sans destination.

## Modèle

Maximiser la valeur nette de récupération et pénaliser les quantités non affectées :

```text
max  sum(p,d) (v_pd - H*c_pd) * x_pd - 0.25 * sum(p) w_p
```

Sous contraintes :

```text
sum(d) x_pd + w_p = A*q_p                       pour tout p
sum(p) x_pd <= K*C_d                            pour tout d
 x_p,redistribution <= d_p                      pour tout p
x_pd = 0 si a_pd = 0
x_pd = 0 si max(0, r_p - L) < theta_d
x_pd, w_p >= 0
```

Le bilan d'approvisionnement est une égalité afin que chaque unité collectée soit soit affectée, soit explicitement comptée comme non affectée. Les capacités sont des bornes supérieures; le solveur peut laisser une capacité inutilisée si l'affectation n'est pas rentable.

## Hypothèses et limites

- Les disponibilités et capacités sont agrégées sur un seul horizon de décision; le projet ne dispose pas encore d'une indexation multi-période pour ce module.
- La demande de redistribution du module 4 borne désormais l'affectation en amont; le facteur de demande du scénario est appliqué aux deux modules.
- Les valeurs sont des points de comparaison, pas une devise. Les poids et la pénalité de gaspillage doivent être justifiés avec l'équipe et les personnes évaluant le projet.
- Le seuil de deux jours est un proxy de planification. Il ne remplace pas une règle de sécurité alimentaire et ne rend pas, à lui seul, un lot propre à la consommation.
- Le coût de manutention dépend de la destination et varie selon le scénario. Il permet une analyse de sensibilité sans changer les données de base.

## Scénarios du module

- `scenario_base.json` : référence.
- `scenario_classification_capacity_minus_25.json` : baisse de 25 % des capacités de classification.
- `scenario_collection_delay_2_days.json` : retard de collecte simulé par déduction de deux jours de durée de conservation restante.
- `scenario_surplus_plus_40.json` : disponibilité augmentée de 40 % en amont.

La page Streamlit peut exécuter chaque scénario à travers le pipeline et comparer les volumes par destination, la valeur nette du module 3 et les quantités sans destination.
