import streamlit as st
#Hay que ejecutar este archivo para abrir el menú de dashboards:
#py -m streamlit run Menu.py

st.set_page_config(
    page_title="Proyecto final",
    page_icon="📊",
    layout="wide"
)

#Tipografia de letra directa de un font de google para no tener que tenerlo descargado
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:wght@500;600;700;800&display=swap');

html, body, [class*="st-"] {
    font-family: 'Inter', sans-serif;
}

h1, h2, h3 {
    font-family: 'Montserrat', sans-serif;
}

h1 {
    font-size: 1.8rem !important;
    font-weight: 700;
}

.bienvenida {
    background-color: rgba(183, 217, 197, 0.20);
    padding: 25px;
    border-radius: 15px;
    margin-top: 15px;
    margin-bottom: 20px;
}

.bienvenida p {
    font-size: 16px;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)


#Titulo
st.title("Precios, consumo y natalidad en México")

st.caption("Análisis Estadístico | 2000–2024")


#Imagen de la portada
st.image(
    "imagenes/portada.png",
    use_container_width=True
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
