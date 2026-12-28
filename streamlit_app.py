import streamlit as st
import pandas as pd

st.set_page_config(page_title="Horarios Nivelatorios", page_icon="📅")
st.title("📅 Consulta de Horario - Nivelatorios 2027-1")

@st.cache_data
def cargar():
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

doc = st.text_input("Número de documento:", placeholder="Ej: 1043649098")

if doc:
    datos = df[df["NUM_DOC"].astype(str) == doc.strip()]
    if len(datos) == 0:
        st.warning("No se encontró el documento")
    else:
        nombre = datos.iloc[0]["NOMBRE"]
        st.success(f"**{nombre}**")
        
        for sem in sorted(datos["SEMANA"].unique()):
            st.subheader(f"Semana {int(sem)}")
            sem_data = datos[datos["SEMANA"] == sem][["DIA_SEMANA", "FRANJA", "COMPETENCIA", "AULA", "PROFESOR"]]
            st.dataframe(sem_data, hide_index=True)
