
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
            family="Inter, sans-serif",
            size=12
        ),
        title=dict(
            font=dict(
                family="Montserrat, sans-serif",
                size=17
            ),
            x=0.02,
            xanchor="left"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=25, r=20, t=65, b=35),
        hoverlabel=dict(
            font_family="Inter, sans-serif"
        )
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
