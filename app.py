import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# ── Configuración de la página (debe ir primero) ──
st.set_page_config(
    page_title="Mi App Streamlit",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Contenido principal ──
st.title("🚀 Mi primera app con Streamlit")
st.subheader("Explorando los componentes básicos")
st.write("Bienvenido a tu primera aplicación de datos.")