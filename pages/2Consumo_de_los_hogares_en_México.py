import streamlit as st
import pandas as pd
import plotly.express as px
from datos_sql import leer_datos_sql

#Importa las funciones de estilo para reutilizarlas en los demas dashboards
from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado


@st.cache_data(ttl=3600)

def leer_df():
    df = leer_datos_sql()

    columnas_necesarias = [
        "Periodo",
        "Consumo",
        "Crecimiento_Consumo",
        "Consumo_Porcentaje_PIB",
    ]

    #Convierte los indicadores a valores numericos
    for columna in columnas_necesarias:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    #Eliminamos todos los datos faltantes
    df = df.dropna(subset=["Periodo", "Consumo"]).copy()
    #Convertir el periodo a integer o numero entero
    df["Periodo"] = df["Periodo"].astype(int)
    #Ordenar a partir de la columna periodo
    df = df.sort_values("Periodo").reset_index(drop=True)

    #El consumo se divide entre un billon para mostrarlo de manera mas simple
    df["Consumo_Billones"] = df["Consumo"] / 1_000_000_000_000

    #Se calcula la diferencia respecto al año anterior
    #Se calcula antes de aplicar los filtros del dashboard
    df["Cambio_Consumo_Billones"] = df["Consumo_Billones"].diff()

    return df


def ajustar_eje_anios(fig, inicio, fin):
    #Muestra todos los años en rangos cortos y uno de cada dos en rangos largos
    paso = 1 if (fin - inicio) <= 12 else 2
    fig.update_xaxes(tick0=inicio, dtick=paso, tickangle=0)
    return fig


def dashboard2():
    #Configuracion de la pagina
    st.set_page_config(
        page_title="Consumo de los hogares | Proyecto final",
        page_icon=":material/shopping_cart:",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    aplicar_estilo_pagina()
    #Carga de datos y paleta de colores
    datos = leer_df()
    paleta = obtener_paleta_pastel()

    #Encabezado del dashboard
    encabezado(
        "Consumo de los hogares en México",
        "¿Cómo ha cambiado el consumo de los hogares y qué proporción representa del PIB?"
    )
    st.subheader(":material/info: Acerca de este análisis")
    with st.container(border=True):
        st.write(
            "En este apartado se analiza la evolución del consumo de los hogares "
            "en México durante el periodo de estudio. Se examina el comportamiento "
            "del gasto de consumo a través del tiempo, sus tasas de crecimiento "
            "anual y su participación en el Producto Interno Bruto (PIB). "
            "También se identifican los aumentos y las disminuciones del consumo "
            "entre un año y otro."
        )
    st.caption(
        "Periodo de análisis: 2000–2024. El consumo se presenta en billones "
        "de pesos constantes."
    )

    #Filtros en la barra lateral
    st.sidebar.header(":material/tune: Filtros")

    inicio, fin = st.sidebar.slider(
        "Rango de años",
        min_value=int(datos["Periodo"].min()),
        max_value=int(datos["Periodo"].max()),
        value=(int(datos["Periodo"].min()), int(datos["Periodo"].max())),
        help="Selecciona los años que deseas analizar."
    )

    #Para calcular cambios y tendencias se necesitan al menos dos años
    if inicio == fin:
        st.warning("Selecciona un rango de al menos dos años.")
        st.stop()

    #Filtra los datos despues de calcular el cambio anual
    filtrado = datos[datos["Periodo"].between(inicio, fin)].copy()

    if len(filtrado) < 2:
        st.warning("No hay suficientes observaciones para el rango seleccionado.")
        st.stop()

    primero = filtrado.iloc[0]
    ultimo = filtrado.iloc[-1]

    #Indicadores del periodo seleccionado
    variacion_acumulada = (
        (ultimo["Consumo"] / primero["Consumo"]) - 1
    ) * 100

    crecimiento_valido = filtrado["Crecimiento_Consumo"].dropna()
    participacion_valida = filtrado["Consumo_Porcentaje_PIB"].dropna()

    crecimiento_promedio = (
        crecimiento_valido.mean() if not crecimiento_valido.empty else None
    )

    participacion_final = ultimo["Consumo_Porcentaje_PIB"]

    #Indicadores principales
    st.divider()
    st.subheader(":material/insights: Indicadores principales")
    st.caption(
        "Resumen del comportamiento del consumo de los hogares "
        "durante el periodo seleccionado."
    )
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        f"Consumo de los hogares en {fin}",
        f"{ultimo['Consumo_Billones']:,.2f} billones",
        border=True
    )
    col1.caption("Consumo expresado en pesos constantes.")

    col2.metric(
        "Variación acumulada del consumo",
        f"{variacion_acumulada:,.2f}%",
        border=True
    )
    col2.caption(f"Cambio total entre {inicio} y {fin}.")

    col3.metric(
        "Crecimiento anual promedio",
        f"{crecimiento_promedio:,.2f}%" if crecimiento_promedio is not None else "Sin datos",
        border=True
    )
    col3.caption("Promedio de las tasas anuales del periodo seleccionado.")

    col4.metric(
        f"Consumo como porcentaje del PIB en {fin}",
        f"{participacion_final:,.2f}%" if pd.notna(participacion_final) else "Sin datos",
        border=True
    )
    col4.caption("Participación del consumo de los hogares en el PIB.")

    st.caption(
        "Nota metodológica: el indicador de consumo corresponde al gasto de "
        "consumo final de los hogares y las instituciones sin fines de lucro "
        "al servicio de los hogares, expresado en moneda local constante. "
        "Las tasas de crecimiento anual y la participación del consumo en el "
        "PIB corresponden a los porcentajes proporcionados por la fuente."
    )

    #Primera fila de graficas
    st.divider()
    colA, colB = st.columns(2)

    #Grafica A: evolucion del consumo de los hogares
    with colA:
        st.subheader(":material/show_chart: Evolución del consumo")
        graficaA = px.line(
            filtrado,
            x="Periodo",
            y="Consumo_Billones",
            title="Consumo de los hogares por año",
            labels={
                "Periodo": "Año",
                "Consumo_Billones": "Billones de pesos constantes",
            },
            markers=True,
        )

        graficaA.update_traces(
            line=dict(color=paleta["verde_oscuro"], width=3),
            marker=dict(
                color=paleta["verde"],
                size=7,
                line=dict(color=paleta["verde_oscuro"], width=1),
            ),
            hovertemplate="Año: %{x}<br>Consumo: %{y:,.2f} billones<extra></extra>",
        )

        ajustar_eje_anios(graficaA, inicio, fin)
        aplicar_estilo_grafica(graficaA, paleta)
        st.plotly_chart(
            graficaA,
            use_container_width=True,
            theme=None
        )

        st.caption(
            f"Esta gráfica muestra la evolución del consumo de los hogares "
            f"entre {inicio} y {fin}. Durante este periodo, el consumo pasó de "
            f"{primero['Consumo_Billones']:,.2f} a "
            f"{ultimo['Consumo_Billones']:,.2f} billones de pesos constantes. "
            "La tendencia permite identificar cómo ha cambiado el gasto de "
            "consumo a través del tiempo."
        )

    #Grafica B: crecimiento porcentual anual del consumo
    with colB:
        st.subheader(":material/trending_up: Crecimiento anual del consumo")

        crecimiento = filtrado.dropna(subset=["Crecimiento_Consumo"]).copy()
        graficaB = px.bar(
            crecimiento,
            x="Periodo",
            y="Crecimiento_Consumo",
            title="Tasa de crecimiento anual (%)",
            labels={
                "Periodo": "Año",
                "Crecimiento_Consumo": "Crecimiento (%)",
            },
        )

        #Verde para crecimientos positivos y amarillo para disminuciones
        colores_barras = [
            paleta["verde"] if valor >= 0 else paleta["amarillo"]
            for valor in crecimiento["Crecimiento_Consumo"]
        ]

        graficaB.update_traces(
            marker_color=colores_barras,
            marker_line_color=paleta["verde_oscuro"],
            marker_line_width=0.6,
            hovertemplate="Año: %{x}<br>Crecimiento: %{y:.2f}%<extra></extra>",
        )

        ajustar_eje_anios(graficaB, inicio, fin)
        aplicar_estilo_grafica(graficaB, paleta)
        graficaB.update_yaxes(zeroline=True, zerolinewidth=1.2)
        st.plotly_chart(
            graficaB,
            use_container_width=True,
            theme=None
        )

        if not crecimiento.empty:
            fila_max = crecimiento.loc[crecimiento["Crecimiento_Consumo"].idxmax()]
            fila_min = crecimiento.loc[crecimiento["Crecimiento_Consumo"].idxmin()]

            st.caption(
                "Las barras muestran el porcentaje de crecimiento o disminución "
                "del consumo respecto al año anterior. "
                f"El crecimiento más alto fue de "
                f"{fila_max['Crecimiento_Consumo']:.2f}% en "
                f"{int(fila_max['Periodo'])}, mientras que el más bajo fue de "
                f"{fila_min['Crecimiento_Consumo']:.2f}% en "
                f"{int(fila_min['Periodo'])}. "
                "Los valores positivos representan crecimiento y los negativos "
                "indican una disminución."
            )
        else:
            st.info("No hay datos de crecimiento para el rango seleccionado.")

    #Segunda fila de graficas
    st.divider()
    colC, colD = st.columns(2)

    #Grafica C: participacion del consumo en el PIB
    with colC:
        st.subheader(":material/pie_chart: Participación del consumo en el PIB")

        participacion = filtrado.dropna(subset=["Consumo_Porcentaje_PIB"]).copy()
        graficaC = px.line(
            participacion,
            x="Periodo",
            y="Consumo_Porcentaje_PIB",
            title="Consumo de los hogares como porcentaje del PIB",
            labels={
                "Periodo": "Año",
                "Consumo_Porcentaje_PIB": "Participación (%)",
            },
            markers=True,
        )

        graficaC.update_traces(
            line=dict(color=paleta["verde_medio"], width=3),
            marker=dict(
                color=paleta["amarillo"],
                size=7,
                line=dict(color=paleta["verde_oscuro"], width=1),
            ),
            hovertemplate="Año: %{x}<br>Participación: %{y:.2f}%<extra></extra>",
        )

        ajustar_eje_anios(graficaC, inicio, fin)
        aplicar_estilo_grafica(graficaC, paleta)
        st.plotly_chart(
            graficaC,
            use_container_width=True,
            theme=None
        )

        if not participacion.empty:
            mayor_participacion = participacion.loc[
                participacion["Consumo_Porcentaje_PIB"].idxmax()
            ]
            menor_participacion = participacion.loc[
                participacion["Consumo_Porcentaje_PIB"].idxmin()
            ]

            st.caption(
                "Esta gráfica muestra qué proporción del Producto Interno Bruto "
                "representa el consumo de los hogares en cada año. "
                f"En el periodo seleccionado, la participación más alta fue de "
                f"{mayor_participacion['Consumo_Porcentaje_PIB']:.2f}% en "
                f"{int(mayor_participacion['Periodo'])}, mientras que la más baja "
                f"fue de {menor_participacion['Consumo_Porcentaje_PIB']:.2f}% en "
                f"{int(menor_participacion['Periodo'])}. "
                "Esto permite observar los cambios en la participación del consumo "
                "dentro de la actividad económica del país."
            )
        else:
            st.info("No hay datos de participación del PIB para el rango seleccionado.")

    #Grafica D: cambio absoluto anual del consumo
    with colD:
        st.subheader(":material/compare_arrows: Cambio anual en el consumo")

        cambio = filtrado.dropna(subset=["Cambio_Consumo_Billones"]).copy()
        graficaD = px.bar(
            cambio,
            x="Periodo",
            y="Cambio_Consumo_Billones",
            title="Aumento o disminución anual del consumo",
            labels={
                "Periodo": "Año",
                "Cambio_Consumo_Billones": "Cambio (billones de pesos constantes)",
            },
        )

        colores_cambio = [
            paleta["verde"] if valor >= 0 else paleta["amarillo"]
            for valor in cambio["Cambio_Consumo_Billones"]
        ]

        graficaD.update_traces(
            marker_color=colores_cambio,
            marker_line_color=paleta["verde_oscuro"],
            marker_line_width=0.6,
            hovertemplate="Año: %{x}<br>Cambio: %{y:,.2f} billones<extra></extra>",
        )

        ajustar_eje_anios(graficaD, inicio, fin)
        aplicar_estilo_grafica(graficaD, paleta)
        graficaD.update_yaxes(zeroline=True, zerolinewidth=1.2)
        st.plotly_chart(
            graficaD,
            use_container_width=True,
            theme=None
        )

        st.caption(
            "Esta gráfica representa la diferencia entre el consumo de un año "
            "y el del año anterior, expresada en billones de pesos constantes. "
            "Las barras positivas indican un aumento del consumo, mientras que "
            "las negativas representan una disminución. Esto permite identificar "
            "los años en los que se presentaron los mayores cambios."
        )

    #Tabla con los datos del rango seleccionado
    with st.expander(":material/table_view: Consultar datos del periodo seleccionado"):
        st.caption(
            "Esta tabla presenta los valores anuales del consumo de los hogares, "
            "su crecimiento, su participación en el PIB y el cambio absoluto "
            "respecto al año anterior."
        )
        columnas_tabla = [
            "Periodo",
            "Consumo_Billones",
            "Crecimiento_Consumo",
            "Consumo_Porcentaje_PIB",
            "Cambio_Consumo_Billones",
        ]

        tabla = filtrado[columnas_tabla].rename(
            columns={
                "Periodo": "Año",
                "Consumo_Billones": "Consumo (billones de pesos constantes)",
                "Crecimiento_Consumo": "Crecimiento anual (%)",
                "Consumo_Porcentaje_PIB": "Consumo como porcentaje del PIB (%)",
                "Cambio_Consumo_Billones": "Cambio anual (billones)",
            }
        )

        st.dataframe(
            tabla,
            use_container_width=True,
            hide_index=True,
        )

    #Pie de pagina
    st.divider()
    st.caption(
        "Proyecto final | Programación para la Extracción de Datos"
    )
if __name__ == "__main__":
    dashboard2()
