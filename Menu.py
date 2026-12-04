
import streamlit as st

from estilos import aplicar_estilo_pagina, encabezado


#Archivo principal para ejecutar el proyecto: py -m streamlit run Menu.py
st.set_page_config(
    page_title="Evolución de los precios y el consumo de los hogares en México y su relación con la natalidad y la fecundidad",
    page_icon=":material/analytics:",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "Proyecto final de Programación para la Extracción de Datos. Análisis económico y demográfico de México, 2000–2024."
    }
)

#Aplicar el estilo general
aplicar_estilo_pagina()
#Encabezado principal
encabezado(
    "Evolución de los precios y el consumo de los hogares en México y su relación con la natalidad y la fecundidad",
    "Evolución económica y demográfica | 2000–2024"
)
# Imagen de portada
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "imagenes/portada.png",
        width=500
    )
st.divider()

# Objetivo general
st.subheader(":material/target: Objetivo general")

with st.container(border=True):
    st.write(
        "Analizar la relación entre la evolución de los precios, "
        "el consumo de los hogares y el comportamiento de la natalidad "
        "y la fecundidad en México durante el periodo de 2000 a 2024, "
        "mediante la extracción, transformación y comparación de datos "
        "económicos y demográficos, para identificar posibles relaciones "
        "estadísticas entre estas variables."
    )
st.divider()

#Presentacion de los dashboards
st.subheader(":material/analytics: Análisis del proyecto")

st.write(
    "El proyecto se divide en tres apartados que permiten examinar "
    "la evolución de los indicadores económicos y demográficos de México. "
    "Selecciona un análisis para consultar sus gráficas y resultados."
)
col1, col2, col3 = st.columns(3)
#rimer dashboard: Precios
with col1:
    with st.container(border=True):
        st.subheader(":material/monitoring: Precios")
        st.write(
            "Examina la evolución del Índice Nacional de Precios "
            "al Consumidor (INPC) y el comportamiento de sus principales "
            "componentes."
        )
        st.write("")

        if st.button(
            "Consultar precios",
            icon=":material/arrow_forward:",
            use_container_width=True,
            key="btn_precios"
        ):
            st.switch_page(
                "pages/1Evolución_de_los_precios.py"
            )

#Segundo dashboard: Consumo
with col2:
    with st.container(border=True):
        st.subheader(":material/shopping_cart: Consumo")
        st.write(
            "Analiza los cambios en el consumo de los hogares, "
            "su crecimiento a través del tiempo y su participación "
            "en el Producto Interno Bruto (PIB)."
        )
        st.write("")
        if st.button(
            "Consultar consumo",
            icon=":material/arrow_forward:",
            use_container_width=True,
            key="btn_consumo"
        ):
            st.switch_page(
                "pages/2Consumo_de_los_hogares_en_México.py"
            )
#Tercer dashboard Natalidad
with col3:
    with st.container(border=True):
        st.subheader(":material/family_restroom: Natalidad")

        st.write(
            "Presenta los cambios en los nacimientos registrados "
            "y la tasa global de fecundidad, para conocer la evolución "
            "demográfica del país."
        )
        st.write("")
        if st.button(
            "Consultar natalidad",
            icon=":material/arrow_forward:",
            use_container_width=True,
            key="btn_natalidad"
        ):
            st.switch_page(
                "pages/3Natalidad_y_fecundidad_en_México.py"
            )
st.divider()

#Informacion complementaria
st.subheader(":material/info: Información del análisis")
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("**:material/calendar_month: Periodo de estudio**")
        st.write("2000–2024")
        st.caption(
            "Se comparan los indicadores correspondientes "
            "a este periodo."
        )
with col2:
    with st.container(border=True):
        st.markdown("**:material/database: Fuentes de información**")
        st.write("INEGI y Banco Mundial")
        st.caption(
            "Datos económicos y demográficos obtenidos "
            "mediante sus servicios de consulta."
        )
#Pie de pagina
st.divider()
st.caption(
    "Proyecto final | Programación para la Extracción de Datos"
)
