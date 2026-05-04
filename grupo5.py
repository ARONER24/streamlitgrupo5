import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Explorador de Datos Pro", layout="wide")

st.title("📊 Explorador de Datos y Correlación")
st.markdown("Carga tu archivo CSV para comenzar el análisis.")

# 1. Carga de archivo
uploaded_file = st.file_uploader("Elige un archivo CSV", type="csv")

if uploaded_file is not None:
    # Lectura de datos
    df = pd.read_csv(uploaded_file)
    
    st.success("✅ ¡Archivo cargado correctamente!")
    
    # 2. Mostrar df.head()
    st.subheader("Primeros registros (df.head)")
    st.dataframe(df.head())

    # 3. Selección de columnas para correlación
    st.divider()
    st.subheader("Análisis de Correlación")
    
    # Filtrar solo columnas numéricas para la correlación
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
    
    if len(numeric_cols) > 1:
        selected_columns = st.multiselect(
            "Selecciona las columnas para calcular la correlación:",
            options=numeric_cols,
            default=numeric_cols[:3] if len(numeric_cols) >= 3 else numeric_cols
        )

        if len(selected_columns) >= 2:
            # Calcular matriz de correlación
            corr_matrix = df[selected_columns].corr()

            # Crear el gráfico
            fig, ax = plt.subplots(figsize=(10, 8))
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", ax=ax)
            
            st.pyplot(fig)
        else:
            st.warning("Selecciona al menos dos columnas para generar el diagrama.")
    else:
        st.error("El archivo no contiene suficientes columnas numéricas para realizar una correlación.")
