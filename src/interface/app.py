import json

import pandas as pd
import plotly.express as px
import streamlit as st

from src.common import SCENARIOS, OUTPUTS, RAW
from src.integration.pipeline import run_pipeline


st.set_page_config(page_title="FOODLOOP NEXUS", page_icon="♻️", layout="wide")
st.title("♻️ FOODLOOP NEXUS")
st.caption("Aide à la décision pour la récupération et la valorisation des surplus alimentaires")
scenario_files = sorted(p.name for p in SCENARIOS.glob("*.json"))
default_index = scenario_files.index("scenario_base.json") if "scenario_base.json" in scenario_files else 0
selected = st.selectbox("Scénario à analyser", scenario_files, index=default_index)
with st.sidebar:
    st.subheader("Données du module 3 (facultatif)")
    profile_upload = st.file_uploader("Profil des produits CSV", type=["csv"], help="Remplace valeurs, éligibilité, durée de conservation et coûts; les quantités restent celles du module 1.")
    capacity_upload = st.file_uploader("Limites de capacité CSV", type=["csv"], help="Réduit les capacités du module 2; les capacités importées ne peuvent pas dépasser celles des infrastructures ouvertes.")
    st.download_button("Télécharger le profil produit exemple", data=(RAW / "surpluses.csv").read_bytes(), file_name="profil_produits.csv", mime="text/csv")
    st.download_button("Télécharger le modèle de capacités", data="destination,capacity\nredistribution,150\ntransformation,120\norganic,180\n", file_name="limites_capacite.csv", mime="text/csv")
try:
    uploaded_profile = pd.read_csv(profile_upload) if profile_upload is not None else None
    uploaded_capacities = pd.read_csv(capacity_upload) if capacity_upload is not None else None
except Exception as exc:
    st.error(f"CSV importé invalide : {exc}")
    uploaded_profile = uploaded_capacities = None


def show_results(summary, kpis):
    st.success(f"Résolution terminée — scénario : {kpis['scenario']}")
    st.dataframe(summary, use_container_width=True, hide_index=True)
    k1, k2, k3 = st.columns(3)
    k1.metric("Satisfaction des bénéficiaires", f"{kpis['redistribution_satisfaction_percent']:.1f}%")
    k2.metric("Surplus affectés", f"{kpis['classification_total_assigned']:.1f}")
    k3.metric("Surplus sans destination", f"{kpis['classification_total_unassigned']:.1f}")

    classification = pd.read_csv(OUTPUTS / "classification_results.csv")
    by_destination = classification.groupby("destination", as_index=False)["quantity"].sum()
    st.subheader("Module 3 — Affectation des surplus")
    st.caption("Les quantités sont exprimées dans l'unité du jeu de données; les valeurs d'objectif sont des points de valeur nette, pas une devise.")
    c1, c2 = st.columns([1.4, 1])
    c1.plotly_chart(px.bar(by_destination, x="destination", y="quantity", color="destination", text_auto=".1f", title="Quantités par destination"), use_container_width=True)
    c2.metric("Valeur nette du modèle", f"{kpis['classification_objective']:.1f}")
    c2.metric("Solveur", kpis["classification_solver"])
    st.dataframe(classification, use_container_width=True, hide_index=True)

    st.subheader("Indicateurs des autres modules")
    for filename in ["sourcing_results.csv", "infrastructure_results.csv", "redistribution_results.csv", "transformation_results.csv", "symbiosis_results.csv", "logistics_results.csv", "resource_results.csv"]:
        path = OUTPUTS / filename
        if path.exists():
            with st.expander(filename):
                st.dataframe(pd.read_csv(path), use_container_width=True, hide_index=True)


run_clicked = st.button("Lancer le scénario", type="primary")
compare_clicked = st.button("Comparer tous les scénarios")
if run_clicked:
    try:
        with st.spinner("Résolution des modules et mise à jour des résultats..."):
            summary = run_pipeline(selected, uploaded_profile, uploaded_capacities)
        with open(OUTPUTS / "kpis.json", encoding="utf-8") as stream:
            kpis = json.load(stream)
        show_results(summary, kpis)
    except Exception as exc:
        st.error(str(exc))
        st.info("Vérifiez les dépendances, la licence Gurobi, les données et la faisabilité du scénario.")
elif compare_clicked:
    comparison = []
    try:
        with st.spinner("Exécution complète de chaque scénario; les résultats affichés seront restaurés sur le scénario sélectionné..."):
            for filename in scenario_files:
                summary = run_pipeline(filename, uploaded_profile, uploaded_capacities)
                with open(OUTPUTS / "kpis.json", encoding="utf-8") as stream:
                    kpis = json.load(stream)
                classified = pd.read_csv(OUTPUTS / "classification_results.csv")
                for destination, group in classified.groupby("destination"):
                    comparison.append({"scenario": kpis["scenario"], "destination": destination, "quantity": float(group["quantity"].sum()), "objective": kpis["classification_objective"], "unassigned": kpis["classification_total_unassigned"]})
            run_pipeline(selected, uploaded_profile, uploaded_capacities)
        result = pd.DataFrame(comparison)
        st.subheader("Comparaison des scénarios — Module 3")
        st.caption("Chaque scénario traverse le pipeline complet. L'objectif est une valeur nette pondérée, pas un montant monétaire.")
        st.plotly_chart(px.bar(result, x="scenario", y="quantity", color="destination", barmode="stack", title="Affectations par destination et scénario"), use_container_width=True)
        metrics = result.groupby("scenario", as_index=False).agg(objective=("objective", "first"), unassigned=("unassigned", "first"))
        c1, c2 = st.columns(2)
        c1.plotly_chart(px.bar(metrics, x="scenario", y="objective", title="Valeur nette de classification"), use_container_width=True)
        c2.plotly_chart(px.bar(metrics, x="scenario", y="unassigned", title="Quantités non affectées"), use_container_width=True)
        st.dataframe(metrics, use_container_width=True, hide_index=True)
        st.info(f"Les tables détaillées sous outputs/ correspondent de nouveau au scénario sélectionné : {selected}.")
    except Exception as exc:
        st.error(str(exc))
        st.info("Vérifiez les dépendances, la licence Gurobi, les données et la faisabilité des scénarios.")
else:
    st.info("Choisissez un scénario et lancez-le, ou comparez tous les scénarios.")
