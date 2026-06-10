import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# Configuración de la página
st.set_page_config(
    page_title="Reportes",
    page_icon="📊",
    layout="wide"
)

# Título principal
st.title("📊 Dashboards y Reportes")

# =========================
# KPIs
# =========================
st.subheader("Indicadores Principales")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Ventas Totales", "$125,000")

with col2:
    st.metric("Clientes Activos", "320")

with col3:
    st.metric("Productos Vendidos", "1,850")

st.divider()

# =========================
# Selector de fechas
# =========================
st.subheader("📅 Seleccionar Rango de Fechas")

rango_fechas = st.date_input(
    "Seleccione un rango de fechas:",
    value=(date(2025, 1, 1), date(2025, 12, 31))
)

st.write("Rango seleccionado:", rango_fechas)

st.divider()

# =========================
# Datos de ejemplo
# =========================
datos = pd.DataFrame({
    "Mes": [
        "Ene", "Feb", "Mar", "Abr", "May", "Jun",
        "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"
    ],
    "Ventas": [
        12000, 15000, 18000, 16000, 22000, 25000,
        24000, 27000, 30000, 28000, 35000, 40000
    ]
})

# =========================
# Gráfico de líneas
# =========================
st.subheader("📈 Ventas por Mes")

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(datos["Mes"], datos["Ventas"], marker="o")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas")
ax.set_title("Ventas Mensuales")
ax.grid(True)

st.pyplot(fig)

st.divider()

# =========================
# Descarga de reporte
# =========================
st.subheader("📥 Descargar Reporte")

csv = datos.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📄 Descargar Reporte CSV",
    data=csv,
    file_name="reporte_ventas.csv",
    mime="text/csv"
)