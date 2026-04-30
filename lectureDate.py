import streamlit as st
from datetime import datetime

# Dictionnaires
jours = {
    0: "lundi",
    1: "mardi",
    2: "mercredi",
    3: "jeudi",
    4: "vendredi",
    5: "samedi",
    6: "dimanche"
}

mois = {
    1: "janvier",
    2: "février",
    3: "mars",
    4: "avril",
    5: "mai",
    6: "juin",
    7: "juillet",
    8: "août",
    9: "septembre",
    10: "octobre",
    11: "novembre",
    12: "décembre"
}

# Interface
st.title("📅 Convertisseur de date")

date_str = st.text_input("Entrez une date au format JJ/MM/AAAA :")

if st.button("Convertir"):
    try:
        date_obj = datetime.strptime(date_str, "%d/%m/%Y")

        jour_semaine = jours[date_obj.weekday()]
        jour = date_obj.day
        mois_nom = mois[date_obj.month]
        annee = date_obj.year
        semaine = date_obj.isocalendar().week

        st.success(f"{date_str} = {jour_semaine} {jour} {mois_nom} {annee} (semaine {semaine})")

    except ValueError:
        st.error("Format invalide. Utilisez JJ/MM/AAAA.")
