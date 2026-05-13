import streamlit as st
import pandas as pd
import plotly.express as px

# Título
st.title("Dashboard de la Empresa")

# Leer Excel
df = pd.read_excel("datos_empresa.xlsx")

# Mostrar tabla
st.subheader("Vista previa de los datos")
st.write(df.head())

# Gráfico de ejemplo
st.subheader("Ventas vs Clientes")
fig = px.scatter(df, x="ventas", y="clientes", size="precio", color="precio",
                 title="Relación entre ventas, clientes y precio")
st.plotly_chart(fig)

    