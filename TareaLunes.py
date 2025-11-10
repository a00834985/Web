import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------
# Cargar datos
# --------------------------
@st.cache_data
def cargar_datos():
    df = pd.read_excel("vendedores.xlsx")
    return df

df = cargar_datos()

<<<<<<< HEAD
st.title("📊 Dashboard de Vendedores")
=======
st.title("Dashboard de Vendedores")
>>>>>>> c4b5bf7 (Clase Noviembre)

# --------------------------
# Filtro por Región
# --------------------------
regiones = df["REGION"].unique().tolist()
region_seleccionada = st.sidebar.selectbox("Selecciona una Región:", ["Todas"] + regiones)

if region_seleccionada != "Todas":
    df_filtrado = df[df["REGION"] == region_seleccionada]
else:
    df_filtrado = df

st.subheader(f"Datos de Vendedores - Región: {region_seleccionada}")
st.dataframe(df_filtrado)

# --------------------------
# Gráficas
# --------------------------
st.subheader("📈 Gráficas de Desempeño")

col1, col2, col3 = st.columns(3)

with col1:
    fig, ax = plt.subplots()
    ax.bar(df_filtrado["NOMBRE"], df_filtrado["UNIDADES VENDIDAS"], color='skyblue')
    ax.set_title("Unidades Vendidas")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots()
    ax.bar(df_filtrado["NOMBRE"], df_filtrado["VENTAS TOTALES"], color='lightgreen')
    ax.set_title("Ventas Totales")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

with col3:
    fig, ax = plt.subplots()
    ax.bar(df_filtrado["NOMBRE"], df_filtrado["PORCENTAJE DE VENTAS"], color='salmon')
    ax.set_title("Porcentaje de Ventas (%)")
    plt.xticks(rotation=45, ha="right")
    st.pyplot(fig)

# --------------------------
# Detalle de un vendedor
# --------------------------
st.subheader("🔍 Consulta un Vendedor Específico")

vendedores = df_filtrado["NOMBRE"].tolist()
vendedor_sel = st.selectbox("Selecciona un vendedor:", vendedores)

vendedor_info = df_filtrado[df_filtrado["NOMBRE"] == vendedor_sel]

st.write("### Información del Vendedor")
st.write(vendedor_info)

st.success("✅ Dashboard listo y funcionando correctamente")
