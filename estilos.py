import streamlit as st


def obtener_paleta_pastel():
    #Colores que se reciclaran para los dashboards a consejo del profe
    return {
        #Colores para las graficas
        "verde_pastel": "#D7EBDD",
        "verde": "#B7D9C5",
        "verde_medio": "#8FBEA3",
        "verde_oscuro": "#52796F",
        "amarillo_pastel": "#FFF2C6",
        "amarillo": "#F4D77B",
        "crema": "#FFF9E8",
        "durazno": "#F6D6BD",
        "coral": "#E8B4A2",

        #Colores del tema oscuro
        "fondo": "#0E1117",
        "panel": "#191F27",
        "texto": "#F3F4F6",
        "texto_secundario": "#AAB4AE",
        "rejilla": "#303943",
        "borde": "#303943",
    }


def aplicar_estilo_grafica(fig, paleta):
    fig.update_layout(
        template="plotly",
        colorway=[
            paleta["verde_pastel"],
            paleta["amarillo"],
            paleta["durazno"],
            paleta["coral"],
            paleta["verde_medio"]
        ],
        font=dict(
            size=12,
            #Texto claro para que se lea sobre el fondo oscuro
            color=paleta["texto"]
        ),
        title=dict(
            font=dict(
                size=17
            ),
            x=0.02,
            xanchor="left"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=25, r=20, t=65, b=35)
    )

    fig.update_xaxes(
        showgrid=False,
        showline=False
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="rgba(128,128,128,0.25)",
        zeroline=False
    )

    return fig


def aplicar_estilo_pagina():
    #Estilo comun para todas las paginas (recuadro del encabezado)
    #No cambia el tipo de letra
    #Se llama una vez, justo despues de st.set_page_config
    st.markdown("""
<style>
/* Recuadro del titulo de cada dashboard */
.encabezado {
    background-color: rgba(183, 217, 197, 0.20);
    border-left: 6px solid #8FBEA3;
    padding: 20px 26px;
    border-radius: 12px;
    margin-bottom: 22px;
}

.encabezado h1 {
    font-size: 1.8rem !important;
    font-weight: 700;
    margin: 0;
    padding: 0;
}

.encabezado p {
    font-size: 16px;
    line-height: 1.5;
    margin: 8px 0 0 0;
    opacity: 0.85;
}
</style>
""", unsafe_allow_html=True)


def encabezado(titulo, pregunta):
    #Titulo del dashboard con la pregunta que responde, en un recuadro
    st.markdown(
        f"""
<div class="encabezado">
    <h1>{titulo}</h1>
    <p>{pregunta}</p>
</div>
""",
        unsafe_allow_html=True
    )
