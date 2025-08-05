import streamlit as st
import pandas as pd

# Título de la aplicación
st.title("Convertir Excel a CSV")

# Cargar archivo Excel
uploaded_file = st.file_uploader("Sube tu archivo Excel", type=["xlsx", "xls"])

if uploaded_file is not None:
    # Leer el archivo Excel
    df = pd.read_excel(uploaded_file)

    # Mostrar los datos
    st.write("Datos del archivo Excel:")
    st.dataframe(df)

    # Botón para descargar como CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Descargar como CSV",
        data=csv,
        file_name='archivo_convertido.csv',
        mime='text/csv'
    )
