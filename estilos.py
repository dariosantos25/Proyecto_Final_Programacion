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
        "amarillo": "#D9B95B",
        "crema": "#FFF9E8",
        "durazno": "#F6D6BD",
        "coral": "#D9957F",
        "terracota": "#B87561",

        #Colores del tema claro
        "fondo": "#FFF9E8",
        "panel": "#FFFFFF",
        "texto": "#263A32",
        "texto_secundario": "#52675C",
        "rejilla": "rgba(82, 121, 111, 0.16)",
        "borde": "#D7EBDD",
    }

def aplicar_estilo_grafica(fig, paleta):
    fig.update_layout(
        template="plotly",
        colorway=[
            paleta["verde_oscuro"],
            paleta["amarillo"],
            paleta["durazno"],
            paleta["coral"],
            paleta["verde_medio"],
            paleta["terracota"]
        ],
        font=dict(
            family="Inter, sans-serif",
            size=12,
            color=paleta["texto"]
        ),
        title=dict(
            font=dict(
                size=17,
                color=paleta["texto"]
            ),
            x=0.02,
            xanchor="left"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=25, r=20, t=65, b=35),
        legend=dict(
            font=dict(
                size=11,
                color=paleta["texto"]
            ),
        ),
        hoverlabel=dict(
            bgcolor=paleta["panel"],
            font=dict(
                color=paleta["texto"]
            ),
            bordercolor=paleta["borde"]
        ),
        hovermode="x unified"
    )

    fig.update_xaxes(
        showgrid=False,
        showline=True,
        linecolor=paleta["borde"],
        tickfont=dict(color=paleta["texto"])
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=paleta["rejilla"],
        showline=False,
        zeroline=False,
        tickfont=dict(color=paleta["texto"])

    )

    return fig




def aplicar_estilo_pagina():
    #Estilo comun para todas las paginas
    #No cambia el tipo de letra
    #Se llama una vez, justo despues de st.set_page_config
    st.markdown("""
    <style>

    /* Recuadro del titulo de cada dashboard */
    .encabezado {
        background-color: rgba(183, 217, 197, 0.25);
        border-left: 6px solid #8FBEA3;
        padding: 20px 26px;
        border-radius: 12px;
        margin-bottom: 22px;
    }

    .encabezado h1 {
        font-size: 1.8rem !important;
        font-weight: 700;
        color: #263A32;
        margin: 0;
        padding: 0;
        letter-spacing: -0.5px;
    }

    .encabezado p {
        font-size: 15px;
        line-height: 1.5;
        color: #52675C;
        margin: 8px 0 0 0;
    }

    /* Tarjetas de informacion */
    .tarjeta-info {
        background-color: rgba(255, 255, 255, 0.75);
        border: 1px solid #D7EBDD;
        border-radius: 12px;
        padding: 18px;
        height: 100%;
    }

    .tarjeta-info h3 {
        font-size: 1.05rem;
        font-weight: 600;
        color: #263A32;
        margin-top: 0;
        margin-bottom: 8px;
    }

    .tarjeta-info p {
        font-size: 14px;
        line-height: 1.5;
        color: #52675C;
        margin-bottom: 0;
    }

    </style>
    """, unsafe_allow_html=True)

def encabezado(titulo, pregunta):
    #Titulo del dashboard con la pregunta que responde, dentro de un recuadro verde
    st.markdown(
        f"""
        <div class="encabezado">
            <h1>{titulo}</h1>
            <p>{pregunta}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

