import streamlit as st
import pandas as pd
import plotly.express as px
from datos_sql import leer_datos_sql

#Importamos los estilos predefinidos
from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado

#Nombres mas faciles para los indicadores INPC
NOMBRES={
    "INPC_General":"General",
    "INPC_Mercancias": "Mercancías",
    "INPC_Servicios": "Servicios",
    "INPC_Agropecuarios":"Agropecuarios",
    "INPC_Energeticos_Gobierno":"Energéticos y tarifas de gobierno",
}
COMPONENTES= [c for c in NOMBRES if c != "INPC_General"]

@st.cache_data(ttl=3600)
def leer_df():
    df=leer_datos_sql()
    #Ordenar los datos cronologicamente
    df=df.sort_values("Periodo").reset_index(drop=True)
    #Inflacion anual del INPC general en %. Se calcula con todas los años
    #antes de filtrar, para no perder el primer año del rango
    df["Inflacion_General"]=df["INPC_General"].pct_change() * 100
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
        page_title="Evolución de los precios | Proyecto final",
        page_icon=":material/monitoring:",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    aplicar_estilo_pagina()
    #leer los datos
    datos = leer_df()
    # Cargar paleta de colores
    paleta = obtener_paleta_pastel()
    #Titulo, subtitulo
    encabezado(
        "Evolución de los precios",
        "¿Cómo han evolucionado los precios de los bienes y servicios en México?"
    )

    #Introduccion del analisis
    st.subheader(":material/info: Acerca de este análisis")

    with st.container(border=True):
        st.write(
            "En este apartado se analiza la evolución de los precios en México "
            "mediante el Índice Nacional de Precios al Consumidor (INPC). "
            "Se examina el comportamiento del índice general y de sus principales "
            "componentes, así como las variaciones anuales y acumuladas durante "
            "el periodo seleccionado."
        )

    #filtros para el sidebar
    st.sidebar.header(":material/tune: Filtros")

    inicio, fin = st.sidebar.slider(
        "Rango de años",
        min_value=int(datos["Periodo"].min()),
        max_value=int(datos["Periodo"].max()),
        value=(int(datos["Periodo"].min()), int(datos["Periodo"].max())),
        help="Selecciona los años que deseas analizar."
    )
    seleccion = st.sidebar.multiselect(
        "Componentes a comparar",
        options=COMPONENTES,
        default=COMPONENTES,
        format_func=lambda c: NOMBRES[c],
        help="Selecciona los componentes del INPC que deseas comparar en las gráficas."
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

    st.divider()

    st.subheader(":material/insights: Indicadores principales")
    st.caption(
        "Resumen de los cambios registrados en el INPC general "
        "durante el periodo seleccionado."
    )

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
        "Nota metodológica: el INPC utilizado corresponde al promedio anual "
        "de los índices mensuales. Por esta razón, la inflación calculada "
        "puede diferir de la variación oficial de diciembre a diciembre."
    )

    #Fila 1, Graficas A y B
    st.divider()
    colA, colB = st.columns(2)

    #Grafica A: INPC general por año
    with colA:
        st.subheader(":material/show_chart: INPC general")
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
            f"Esta gráfica muestra la evolución del INPC general entre {inicio} y {fin}. "
            f"Durante este periodo, el índice pasó de {primero['INPC_General']:.1f} "
            f"a {ultimo['INPC_General']:.1f} puntos. Una pendiente más pronunciada "
            "indica un mayor incremento del índice entre los años observados."
        )

    #Grafica B: componentes elegidos en el multiselect
    with colB:
        st.subheader(":material/tune: Componentes del INPC")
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
                "Cada línea representa uno de los componentes seleccionados del INPC. "
                "La comparación permite observar cómo han evolucionado los índices "
                "a través del tiempo. "
                f"En {fin}, el componente seleccionado con el índice más alto es "
                f"{NOMBRES[mayor]} ({ultimo[mayor]:.1f} puntos)."
            )
        else:
            st.warning("Selecciona al menos un componente en la barra lateral.")

    #Fila2, graficas c y d
    st.divider()
    colC, colD = st.columns(2)

    #Grafica C: inflacion anual del INPC general
    with colC:
        st.subheader(":material/trending_up: Inflación anual")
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
        if not inflacion.empty:
            fila_max = inflacion.loc[inflacion["Inflacion_General"].idxmax()]
            fila_min = inflacion.loc[inflacion["Inflacion_General"].idxmin()]

            st.caption(
                "Las barras representan la variación porcentual del INPC general "
                "respecto al año anterior. "
                f"La inflación más alta del periodo fue de "
                f"{fila_max['Inflacion_General']:.1f}% en "
                f"{int(fila_max['Periodo'])}, mientras que la más baja fue de "
                f"{fila_min['Inflacion_General']:.1f}% en "
                f"{int(fila_min['Periodo'])}."
            )
        else:
            st.info("No hay suficientes datos para calcular la inflación del periodo.")

    #Grafica D: variacion acumulada de cada componente en el rango
    with colD:
        st.subheader(":material/compare_arrows: Variación acumulada")
        componentes_graficaD = ["INPC_General"] + seleccion
        acumulada = pd.DataFrame({
            "Componente": [NOMBRES[c] for c in componentes_graficaD],
            "Variación (%)": [
                (ultimo[c] / primero[c] - 1) * 100
                for c in componentes_graficaD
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
        if len(acumulada) > 1:
            mayor_var = acumulada.iloc[-1]
            menor_var = acumulada.iloc[0]
            st.caption(
                f"Esta gráfica compara el incremento acumulado de los índices "
                f"entre {inicio} y {fin}. El mayor aumento corresponde a "
                f"{mayor_var['Componente']} "
                f"({mayor_var['Variación (%)']:.1f}%), mientras que el menor "
                f"corresponde a {menor_var['Componente']} "
                f"({menor_var['Variación (%)']:.1f}%)."
            )
        else:
            st.caption(
                f"Se muestra la variación acumulada del INPC general entre "
                f"{inicio} y {fin}, que sirve como referencia para comparar "
                "los cambios de los componentes."
            )
    #tabla con los datos seleccionados vaya
    with st.expander(":material/table_view: Consultar datos del periodo seleccionado" ):
        st.caption(
            "Esta tabla contiene los valores anuales del INPC general, "
            "sus componentes y la inflación calculada para el periodo."
        )
        st.dataframe(
            filtrado,
            use_container_width=True,
            hide_index=True
        )

    #Pie de pagina
    st.divider()
    st.caption(
        "Proyecto final | Programación para la Extracción de Datos"
    )

if __name__ == "__main__":
    dashboard1()