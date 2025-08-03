
import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.title("La Piccolina ERP Dashboard 🍝")

# Load data
ventas = pd.read_csv("sim_datos_dashboard_piccolina.csv")
turnos = pd.read_csv("turnos_piccolina.csv")
menu = pd.read_csv("menu_items.txt")

# Sidebar filters
with st.sidebar:
    st.header("Filtros")
    fecha = st.selectbox("Selecciona fecha", sorted(ventas['Fecha'].unique()))
    zona = st.multiselect("Zona", ventas['Zona'].unique(), default=ventas['Zona'].unique())
    persona = st.multiselect("Personal", ventas['Personal'].unique(), default=ventas['Personal'].unique())

# Filter data
df = ventas[(ventas['Fecha'] == fecha) & 
            (ventas['Zona'].isin(zona)) & 
            (ventas['Personal'].isin(persona))]

# KPIs
st.metric("Ventas Totales", f"$ {df['Ventas'].sum():,}")
st.metric("Mesas Atendidas", df['Mesas Atendidas'].sum())
st.metric("Propinas Totales", f"$ {df['Propinas'].sum():,}")

# Charts
st.bar_chart(df.groupby("Zona")["Ventas"].sum())
st.bar_chart(df.groupby("Personal")["Propinas"].sum())

# Menu view
with st.expander("Ver Carta de Platos 🍽️"):
    st.dataframe(menu)
