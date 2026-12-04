#imports necesarios
import streamlit as st
import pandas as pd
import plotly.express as px
from datos_sql import leer_datos_sql

#Importamos los estilos predefinidos
from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado

#Nombres mas faciles para los indicadores INPC
NOMBRES = {
    "INPC_General": "General",
    "INPC_Mercancias": "Mercancías",
    "INPC_Servicios": "Servicios",
    "INPC_Agropecuarios": "Agropecuarios",
    "INPC_Energeticos_Gobierno": "Energéticos y tarifas de gobierno",
}
COMPONENTES = [c for c in NOMBRES if c != "INPC_General"]


@st.cache_data
def leer_df():
    df = leer_datos_sql()
    #Inflacion anual del INPC general en %. Se calcula con todas los años
    #antes de filtrar, para no perder el primer año del rango
    df["Inflacion_General"] = df["INPC_General"].pct_change() * 100
    return df


def ajustar_eje_anios(fig, inicio, fin):
    #Si el rango es largo (mas de 12) se muestra un año si y uno no para que no se vea chafa
    #Se cuenta desde el ultimo año para que salga el 2024 cuadno se ocupe
    paso = 1 if (fin - inicio) <= 12 else 2
    fig.update_xaxes(tick0=fin, dtick=paso, tickangle=0)
    return fig


def dashboard1():
    #Titulo de la ventana y simbolo
    st.set_page_config(
        page_title="Evolución de los precios",
        page_icon="📊",
        layout="wide"
    )
    aplicar_estilo_pagina()
    #leer los datos
    datos = leer_df()
    # Cargar paleta de colores
    paleta = obtener_paleta_pastel()
    #Titulo, subtitulo
    encabezado(
        "Dashboard 1: Evolución de los precios",
        "¿Cómo han evolucionado los precios de los bienes y servicios en México?"
    )

    #filtros para el sidebar
    st.sidebar.header(" 🔎︎ Filtros")
    inicio, fin = st.sidebar.slider(
        "Rango de años",
        min_value=int(datos["Periodo"].min()),
        max_value=int(datos["Periodo"].max()),
        value=(int(datos["Periodo"].min()), int(datos["Periodo"].max()))
    )
    seleccion = st.sidebar.multiselect(
        "Componentes a comparar",
        options=COMPONENTES,
        default=COMPONENTES,
        format_func=lambda c: NOMBRES[c]
    )

    #Con un solo año no se puede calcular inflacion ni variacion
    #antes salia error pero ahora un mensaje para que pongan minimo 2
    if inicio == fin:
        st.warning("Elige un rango de al menos dos años en la barra lateral.")
        st.stop()

    #Filtrar los datos por el rango de años
    filtrado = datos[datos["Periodo"].between(inicio, fin)]

    #indicadores
    primero = filtrado.iloc[0]
    ultimo = filtrado.iloc[-1]
    variacion = (ultimo["INPC_General"] / primero["INPC_General"] - 1) * 100
    inflacion_prom = filtrado["Inflacion_General"].mean()  #ignora el NaN de 2000

    col1, col2, col3 = st.columns(3)
    col1.metric(
        f"INPC general en {inicio} (puntos de índice)",
        f"{primero['INPC_General']:.1f} pts",
        border=True
    )
    col1.caption(
        "Nivel del índice en el primer año del rango. Se mide en puntos "
        "de índice (en 2018 vale cerca de 100), no en pesos ni en porcentaje."
    )
    col2.metric(
        f"INPC general en {fin} (puntos de índice)",
        f"{ultimo['INPC_General']:.1f} pts",
        delta=f"{variacion:.1f}% acumulado",
        border=True
    )
    col2.caption(
        "Nivel del índice en el último año del rango. La flecha indica "
        "cuánto cambió (%) respecto al primer año."
    )
    col3.metric(
        "Inflación promedio anual (% por año)",
        f"{inflacion_prom:.2f}%",
        border=True
    )
    col3.caption(
        "Promedio de la inflación de cada año del rango. Indica en cuánto "
        "subieron los precios, en promedio, de un año al siguiente."
    )
    st.caption(
        "Nota: el INPC se calcula aquí como promedio anual de los índices "
        "mensuales, por lo que la inflación anual puede diferir de la cifra "
        "oficial de diciembre a diciembre."
    )

    #Fila 1, Graficas A y B
    st.divider()
    colA, colB = st.columns(2)

    #Grafica A: INPC general por año
    with colA:
        st.subheader("INPC general")
        graficaA = px.line(
            filtrado,
            x="Periodo",
            y="INPC_General",
            title="Evolución del INPC general",
            labels={"Periodo": "Año", "INPC_General": "Índice INPC (puntos)"},
            markers=True
        )
        ajustar_eje_anios(graficaA, inicio, fin)

        aplicar_estilo_grafica(graficaA, paleta)

        graficaA.update_traces(
            line=dict(color=paleta["verde_oscuro"], width=3),
            marker=dict(
                color=paleta["verde"],
                size=7,
                line=dict(color=paleta["verde_oscuro"], width=1)
            )
        )

        st.plotly_chart(
            graficaA,
            use_container_width=True,
            theme=None
        )
        st.caption(
            f"Muestra el nivel del índice año por año. Entre {inicio} y {fin} "
            f"pasó de {primero['INPC_General']:.1f} a "
            f"{ultimo['INPC_General']:.1f} puntos. Entre más empinada la "
            "línea, más rápido suben los precios."
        )

    #Grafica B: componentes elegidos en el multiselect
    with colB:
        st.subheader("Componentes del INPC")
        if seleccion:
            #se pasa a formato largo para tener una linea por componente
            largo = filtrado.melt(
                id_vars="Periodo",
                value_vars=seleccion,
                var_name="Componente",
                value_name="Índice"
            )
            largo["Componente"] = largo["Componente"].map(NOMBRES)
            graficaB = px.line(
                largo,
                x="Periodo",
                y="Índice",
                color="Componente",
                title="Comparación de los componentes del INPC",
                labels={"Periodo": "Año", "Índice": "Índice (puntos)"},
                color_discrete_sequence=[
                    paleta["verde_oscuro"],
                    paleta["amarillo"],
                    paleta["verde_medio"],
                    paleta["durazno"],
                    paleta["coral"]
                ]
            )
            #para ajustar la leyenda de la grafica, para que quede abajo y se aproveche
            #mas el espacio vaya
            ajustar_eje_anios(graficaB, inicio, fin)

            aplicar_estilo_grafica(graficaB, paleta)

            graficaB.update_layout(
                legend_title_text="",
                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.3,
                    xanchor="left",
                    x=0
                )
            )

            st.plotly_chart(
                graficaB,
                use_container_width=True,
                theme=None
            )
            mayor = ultimo[seleccion].astype(float).idxmax()
            st.caption(
                "Cada línea es un componente del INPC. Como todos valen cerca "
                "de 100 en 2018, la distancia entre líneas muestra cuáles han "
                f"subido más que otros. En {fin}, el índice más alto es el de "
                f"{NOMBRES[mayor]} ({ultimo[mayor]:.1f} puntos)."
            )
        else:
            st.warning("Selecciona al menos un componente en la barra lateral.")

    #Fila2, graficas c y d
    st.divider()
    colC, colD = st.columns(2)

    #Grafica C: inflacion anual del INPC general
    with colC:
        st.subheader("Inflación anual")
        inflacion = filtrado.dropna(subset=["Inflacion_General"])
        graficaC = px.bar(
            inflacion,
            x="Periodo",
            y="Inflacion_General",
            title="Inflación anual del INPC general (%)",
            labels={"Periodo": "Año", "Inflacion_General": "Inflación (%)"}
        )
        ajustar_eje_anios(graficaC, inicio, fin)

        aplicar_estilo_grafica(graficaC, paleta)

        graficaC.update_traces(
            marker_color=paleta["verde"],
            marker_line_color=paleta["verde_oscuro"],
            marker_line_width=0.6
        )

        st.plotly_chart(
            graficaC,
            use_container_width=True,
            theme=None
        )
        fila_max = inflacion.loc[inflacion["Inflacion_General"].idxmax()]
        fila_min = inflacion.loc[inflacion["Inflacion_General"].idxmin()]
        st.caption(
            "Cada barra es cuánto subieron los precios (%) respecto al año "
            f"anterior. La inflación más alta del rango fue de "
            f"{fila_max['Inflacion_General']:.1f}% en {int(fila_max['Periodo'])} "
            f"y la más baja de {fila_min['Inflacion_General']:.1f}% en "
            f"{int(fila_min['Periodo'])}."
        )

    #Grafica D: variacion acumulada de cada componente en el rango
    with colD:
        st.subheader("Variación acumulada")
        acumulada = pd.DataFrame({
            "Componente": [NOMBRES[c] for c in NOMBRES],
            "Variación (%)": [
                (ultimo[c] / primero[c] - 1) * 100 for c in NOMBRES
            ]
        }).sort_values("Variación (%)")
        graficaD = px.bar(
            acumulada,
            x="Variación (%)",
            y="Componente",
            orientation="h",
            title=f"Variación acumulada del INPC, {inicio}-{fin} (%)",
            text_auto=".1f"
        )
        aplicar_estilo_grafica(graficaD, paleta)

        graficaD.update_traces(
            marker_color=[
                paleta["amarillo"],
                paleta["durazno"],
                paleta["verde"],
                paleta["verde_medio"],
                paleta["verde_oscuro"]
            ],
            marker_line_width=0.6,
            marker_line_color=paleta["verde_oscuro"]
        )

        st.plotly_chart(
            graficaD,
            use_container_width=True,
            theme=None
        )
        mayor_var = acumulada.iloc[-1]
        menor_var = acumulada.iloc[0]
        st.caption(
            f"Compara cuánto subió cada índice (%) entre {inicio} y {fin}. "
            f"{mayor_var['Componente']} subió más ({mayor_var['Variación (%)']:.1f}%) "
            f"y {menor_var['Componente']} subió menos "
            f"({menor_var['Variación (%)']:.1f}%)."
        )

    #tabla con los datos seleccionados vaya
    with st.expander("Ver datos del rango seleccionado"):
        st.dataframe(filtrado, use_container_width=True)


if __name__ == "__main__":
    dashboard1()