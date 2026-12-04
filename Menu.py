import streamlit as st
from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado

#Hay que ejecutar este archivo para abrir el menú de dashboards:
#py -m streamlit run Menu.py

st.set_page_config(
    page_title="Proyecto final",
    page_icon="📊",
    layout="wide"
)



#Titulo
encabezado("Precios, consumo y natalidad en México",
               "Análisis Estadístico | 2000–2024")

#Imagen de la portada
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "imagenes/portada.png",
        width=500
    )


#Descripcion
st.markdown("""
<div class="bienvenida">
    <h3>Objetivo general</h3>
    <p>
        Analizar la relación entre la evolución de los precios, 
        el consumo de los hogares y el comportamiento de la natalidad 
        y la fecundidad en México durante el periodo de 2000 a 2024,
         mediante la extracción, transformación y comparación de datos 
         económicos y demográficos, para identificar posibles relaciones 
         estadísticas entre estas variables.
    </p>
</div>
""", unsafe_allow_html=True)


#Temas del proyecto
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("01. Precios")
    st.write("Evolución del índice nacional de precios al consumidor.")

with col2:
    st.subheader("02. Consumo")
    st.write("Comportamiento del consumo de los hogares y su participación en el PIB.")

with col3:
    st.subheader("03. Natalidad")
    st.write("Cambios en los nacimientos y la fecundidad en México.")


st.divider()

st.caption(
    "Utiliza el menú lateral para navegar entre los dashboards."
)
