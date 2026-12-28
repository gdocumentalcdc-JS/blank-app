import streamlit as st
import pandas as pd

st.set_page_config(page_title="Horarios Nivelatorios", page_icon="📅")
st.title("📅 Consulta de Horario")

@st.cache_data
def cargar():
    # Leer todas las semanas y combinar
    dfs = []
    for sem in [1, 2, 3]:
        try:
            df = pd.read_excel("Horarios_Estudiantes.xlsx", sheet_name=f"Semana_{sem}")
            df["SEMANA"] = sem
            dfs.append(df)
        except:
            pass
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()

df = cargar()

doc = st.text_input("Número de documento:")

if doc:
    datos = df[df["NUM_DOC"].astype(str) == doc.strip()]
    if len(datos) == 0:
        st.warning("No encontrado")
    else:
        st.success(datos.iloc[0]["NOMBRE"])
        st.dataframe(datos[["SEMANA", "DIA_SEMANA", "FRANJA", "COMPETENCIA", "AULA", "PROFESOR"]])
