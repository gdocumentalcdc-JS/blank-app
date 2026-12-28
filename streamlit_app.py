import streamlit as st
import pandas as pd

st.set_page_config(page_title="Horarios Nivelatorios", page_icon="📅")
st.title("📅 Consulta de Horario")

@st.cache_data
def cargar():
    return pd.read_excel("Horarios_Estudiantes.xlsx")

df = cargar()

doc = st.text_input("Número de documento:")

if doc:
    datos = df[df["NUM_DOC"].astype(str) == doc.strip()]
    if len(datos) == 0:
        st.warning("No encontrado")
    else:
        st.success(datos.iloc[0]["NOMBRE"])
        st.dataframe(datos[["SEMANA", "DIA_SEMANA", "FRANJA", "COMPETENCIA", "AULA", "PROFESOR"]])
