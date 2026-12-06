import streamlit as st
import pandas as pd
from src.common import SCENARIOS, OUTPUTS
from src.integration.pipeline import run_pipeline

st.set_page_config(page_title="FOODLOOP NEXUS",page_icon="♻️",layout="wide")
st.title("♻️ FOODLOOP NEXUS")
st.caption("Plateforme intégrée d'aide à la décision pour la récupération et la valorisation des surplus alimentaires")
scenario_files=sorted(p.name for p in SCENARIOS.glob("*.json"))
selected=st.selectbox("Choisir un scénario",scenario_files,index=scenario_files.index("scenario_base.json") if "scenario_base.json" in scenario_files else 0)
if st.button("Lancer l'optimisation",type="primary"):
    try:
        with st.spinner("Résolution des huit modules avec Gurobi..."):
            summary=run_pipeline(selected)
        st.success("Optimisation terminée.")
        st.dataframe(summary,use_container_width=True)
        kpis=pd.read_json(OUTPUTS/"kpis.json",typ="series")
        c1,c2=st.columns(2)
        c1.metric("Satisfaction de la redistribution",f"{kpis['redistribution_satisfaction_percent']:.1f}%")
        c2.metric("Production biogaz (indicateur proxy)",f"{kpis['biogas_output_proxy']:.2f}")
        st.subheader("Résultats par module")
        for filename in ["sourcing_results.csv","infrastructure_results.csv","classification_results.csv","redistribution_results.csv","transformation_results.csv","symbiosis_results.csv","logistics_results.csv","resource_results.csv"]:
            path=OUTPUTS/filename
            if path.exists():
                with st.expander(filename): st.dataframe(pd.read_csv(path),use_container_width=True)
    except Exception as e:
        st.error(str(e))
        st.info("Vérifiez l'installation de Gurobi, la licence, les données et les capacités choisies.")
else:
    st.info("Sélectionnez un scénario puis lancez l'optimisation. Les résultats apparaîtront ici.")
