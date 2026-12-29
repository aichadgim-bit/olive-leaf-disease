from pathlib import Path
import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

@st.cache_resource
def charger_modele():
    return tf.keras.models.load_model(Path(__file__).parent / "mobilenet.keras")

classes = ["Aculus olearius (acarien)", "Feuille saine", "Œil de paon"]
conseils = ["Faire confirmer par un agronome avant un traitement acaricide.",
            "Pas de traitement indiqué, continuer à surveiller.",
            "Faire confirmer par un agronome avant un traitement fongicide."]

st.title("Diagnostic des feuilles d'olivier")
fichier = st.file_uploader("Photo d'une feuille sur fond clair", type=["jpg", "jpeg", "png"])
if fichier:
    image = Image.open(fichier).convert("RGB")
    st.image(image, width=400)
    x = np.array(image.resize((224, 224)), dtype="float32")[None] / 255.0
    p = charger_modele().predict(x, verbose=0)[0]
    k = int(p.argmax())
    st.subheader(f"{classes[k]} (score : {p[k]:.0%})")
    st.write(conseils[k])
    st.caption("Aide à la décision uniquement : le modèle peut se tromper.")
