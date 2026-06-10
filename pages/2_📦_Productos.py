import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(
    page_title="Productos",
    page_icon="📦"
)

# Título principal
st.title("📦 Catálogo de Productos")

# Imagen
st.image(
    "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d",
    caption="Catálogo de productos",
    use_container_width=True
)

# DataFrame de productos
productos = pd.DataFrame({
    "Nombre": [
        "Laptop",
        "Mouse",
        "Teclado",
        "Monitor",
        "Audífonos"
    ],
    "Categoría": [
        "Tecnología",
        "Accesorios",
        "Accesorios",
        "Tecnología",
        "Audio"
    ],
    "Precio": [
        2500,
        80,
        150,
        900,
        200
    ],
    "Stock": [
        10,
        50,
        30,
        15,
        25
    ]
})

# Filtro por categoría
categorias = st.multiselect(
    "Selecciona una o más categorías:",
    options=productos["Categoría"].unique(),
    default=productos["Categoría"].unique()
)

productos_filtrados = productos[
    productos["Categoría"].isin(categorias)
]

# Mostrar total de productos
st.metric(
    label="Total de productos",
    value=len(productos_filtrados)
)

# Mostrar tabla
st.subheader("Listado de productos")
st.dataframe(productos_filtrados)

# Gráfico de barras
st.subheader("Precio por producto")

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(
    productos_filtrados["Nombre"],
    productos_filtrados["Precio"],
    color="skyblue"
)

ax.set_xlabel("Producto")
ax.set_ylabel("Precio")
ax.set_title("Precio por Producto")

st.pyplot(fig)