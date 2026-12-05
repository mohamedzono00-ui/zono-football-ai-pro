import streamlit as st
import math
from datetime import date

st.set_page_config(
    page_title="ZONO FOOTBALL AI PRO",
    page_icon="⚽",
    layout="centered"
)

st.title("⚽ ZONO FOOTBALL AI PRO")
st.caption("Application intelligente d'analyse football")

st.success("Bienvenue dans ZONO FOOTBALL AI PRO")

st.header("📊 Analyse d'un match")

championnat = st.text_input("Championnat")
domicile = st.text_input("Équipe à domicile")
exterieur = st.text_input("Équipe à l'extérieur")
date_match = st.date_input("Date du match", date.today())

st.subheader("Statistiques des équipes")

col1, col2 = st.columns(2)

with col1:
    st.write("🏠 " + (domicile or "Domicile"))
    buts_dom = st.number_input("Buts marqués / match", 0.0, 5.0, 1.5)
    encaisses_dom = st.number_input("Buts encaissés / match", 0.0, 5.0, 1.0)

with col2:
    st.write("✈️ " + (exterieur or "Extérieur"))
    buts_ext = st.number_input("Buts marqués / match ", 0.0, 5.0, 1.2)
    encaisses_ext = st.number_input("Buts encaissés / match ", 0.0, 5.0, 1.3)

def poisson(lam, k):
    return (math.exp(-lam) * lam**k) / math.factorial(k)

if st.button("🔍 ANALYSER LE MATCH", use_container_width=True):

    if not championnat or not domicile or not exterieur:
        st.error("Remplis les noms des équipes et le championnat.")

    elif domicile.lower() == exterieur.lower():
        st.error("Choisis deux équipes différentes.")

    else:
        # Modèle de démonstration basé sur les statistiques saisies
        attaque_dom = (buts_dom + encaisses_ext) / 2
        attaque_ext = (buts_ext + encaisses_dom) / 2

        resultats = []

        for i in range(6):
            for j in range(6):
                p = poisson(attaque_dom, i) * poisson(attaque_ext, j)
                resultats.append((i, j, p))

        victoire = sum(p for i, j, p in resultats if i > j)
        nul = sum(p for i, j, p in resultats if i == j)
        defaite = sum(p for i, j, p in resultats if i < j)

        over = sum(p for i, j, p in resultats if i+j >= 3)
        btts = sum(p for i, j, p in resultats if i > 0 and j > 0)

        meilleur = max(resultats, key=lambda x: x[2])

        st.divider()
        st.header("📈 RÉSULTATS DE L'ANALYSE")

        st.write(f"🏆 {championnat}")
        st.write(f"🏠 {domicile} - ✈️ {exterieur}")
        st.write(f"📅 {date_match}")

        st.subheader("Probabilités 1X2")

        st.metric("Victoire domicile", f"{victoire*100:.1f}%")
        st.metric("Match nul", f"{nul*100:.1f}%")
        st.metric("Victoire extérieur", f"{defaite*100:.1f}%")

        st.subheader("⚽ Score exact estimé")
        st.success(f"{domicile} {meilleur[0]} - {meilleur[1]} {exterieur}")

        st.subheader("Buts")

        st.metric("Over 2,5", f"{over*100:.1f}%")
        st.metric("Under 2,5", f"{(1-over)*100:.1f}%")
        st.metric("BTTS - Les deux équipes marquent",
                  f"{btts*100:.1f}%")

        st.info(
            "Analyse expérimentale : les statistiques sont saisies "
            "manuellement. Ce modèle ne récupère pas encore les données "
            "réelles des championnats."
        )

st.divider()
st.caption("ZONO FOOTBALL AI PRO | Version 1.0")
