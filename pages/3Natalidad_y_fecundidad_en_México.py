import streamlit as st
import pandas as pd
import plotly.express as px
from datos_sql import leer_datos_sql

from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado



def leer_df():

    df = leer_datos_sql()

    columnas_numericas = [
        "Nacimientos",
        "Fecundidad",
        "INPC_General",
        "Consumo"
    ]

    for columna in columnas_numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    df = df.sort_values("Periodo")

    #Variación porcentual anual de nacimientos
    df["Variacion_Nacimientos"] = df["Nacimientos"].pct_change() * 100

    return df


def dashboard3():
    aplicar_estilo_pagina()
    encabezado("Dashboard 3: Natalidad y fecundidad en México (2000–2024)",
               "Análisis de la evolución de los nacimientos, la fecundidad "
        "y su relación estadística con los precios y el consumo.")


    df = leer_df()
    paleta = obtener_paleta_pastel()

    #Filtro de años
    st.sidebar.header(" 🔎︎ Filtros")

    anio_min = int(df["Periodo"].min())
    anio_max = int(df["Periodo"].max())

    rango = st.sidebar.slider(
        "Selecciona el periodo:",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max)
    )

    df_filtrado = df[
        (df["Periodo"] >= rango[0]) &
        (df["Periodo"] <= rango[1])
    ].copy()

    #Indicadores principales
    st.subheader("Indicadores principales")

    nacimientos_inicial = df_filtrado["Nacimientos"].iloc[0]
    nacimientos_final = df_filtrado["Nacimientos"].iloc[-1]

    fecundidad_inicial = df_filtrado["Fecundidad"].iloc[0]
    fecundidad_final = df_filtrado["Fecundidad"].iloc[-1]

    cambio_nacimientos = (
        (nacimientos_final / nacimientos_inicial) - 1
    ) * 100

    cambio_fecundidad = (
        (fecundidad_final / fecundidad_inicial) - 1
    ) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Nacimientos en el último año",
        f"{nacimientos_final:,.0f}",
        border=True
    )

    col2.metric(
        "Cambio de nacimientos",
        f"{cambio_nacimientos:.2f}%",
        border=True
    )

    col3.metric(
        "Tasa de fecundidad final",
        f"{fecundidad_final:.3f}",
        border=True
    )

    col4.metric(
        "Cambio de fecundidad",
        f"{cambio_fecundidad:.2f}%",
        border=True
    )

    st.divider()

    #Seccion 1: Natalidad
    st.subheader("1. Evolución de los nacimientos")

    col1, col2 = st.columns(2)

    with col1:

        graficaA = px.line(
            df_filtrado,
            x="Periodo",
            y="Nacimientos",
            markers=True,
            title="Número de nacimientos por año",
            labels={
                "Periodo": "Año",
                "Nacimientos": "Número de nacimientos"
            }
        )

        graficaA.update_traces(
            line=dict(color=paleta["verde_oscuro"], width=3),
            marker=dict(color=paleta["verde"], size=7)
        )

        aplicar_estilo_grafica(graficaA, paleta)

        st.plotly_chart(
            graficaA,
            use_container_width=True,
            theme=None
        )

    with col2:

        graficaB = px.bar(
            df_filtrado,
            x="Periodo",
            y="Variacion_Nacimientos",
            title="Variación porcentual anual de nacimientos",
            labels={
                "Periodo": "Año",
                "Variacion_Nacimientos": "Variación (%)"
            }
        )

        graficaB.update_traces(
            marker_color=paleta["amarillo"],
            marker_line_color=paleta["verde_oscuro"],
            marker_line_width=1
        )

        aplicar_estilo_grafica(graficaB, paleta)

        st.plotly_chart(
            graficaB,
            use_container_width=True,
            theme=None
        )

    #Seccion 2: Fecundidad
    st.subheader("2. Evolución de la fecundidad")

    graficaC = px.line(
        df_filtrado,
        x="Periodo",
        y="Fecundidad",
        markers=True,
        title="Tasa de fecundidad por año",
        labels={
            "Periodo": "Año",
            "Fecundidad": "Hijos por mujer"
        }
    )

    graficaC.update_traces(
        line=dict(color=paleta["verde_medio"], width=3),
        marker=dict(color=paleta["verde_oscuro"], size=7)
    )

    aplicar_estilo_grafica(graficaC, paleta)

    st.plotly_chart(
        graficaC,
        use_container_width=True,
        theme=None
    )

    st.divider()

    #Seccion 3: Matriz de correlacion
    st.subheader("3. Relación estadística entre las variables")

    st.write(
        "La matriz permite identificar qué tan relacionadas están "
        "estadísticamente las variables seleccionadas."
    )

    columnas_correlacion = [
        "INPC_General",
        "Consumo",
        "Nacimientos",
        "Fecundidad"
    ]

    nombres_variables = {
        "INPC_General": "INPC general",
        "Consumo": "Consumo",
        "Nacimientos": "Nacimientos",
        "Fecundidad": "Fecundidad"
    }

    matriz = df_filtrado[columnas_correlacion].corr()

    matriz = matriz.rename(
        index=nombres_variables,
        columns=nombres_variables
    )

    graficaD = px.imshow(
        matriz,
        text_auto=".2f",
        color_continuous_scale=[
            paleta["durazno"],
            paleta["crema"],
            paleta["verde"]
        ],
        zmin=-1,
        zmax=1,
        title="Matriz de correlación de variables"
    )

    aplicar_estilo_grafica(graficaD, paleta)

    st.plotly_chart(
        graficaD,
        use_container_width=True,
        theme=None
    )

    #Seccion 4: Diagrama de dispersion
    st.subheader("4. Exploración de relaciones entre variables")

    col1, col2 = st.columns(2)

    with col1:

        variable_x = st.selectbox(
            "Selecciona la variable del eje X:",
            columnas_correlacion,
            index=0,
            format_func=lambda x: nombres_variables[x]
        )

    with col2:

        variable_y = st.selectbox(
            "Selecciona la variable del eje Y:",
            columnas_correlacion,
            index=2,
            format_func=lambda x: nombres_variables[x]
        )

    graficaE = px.scatter(
        df_filtrado,
        x=variable_x,
        y=variable_y,
        hover_name="Periodo",
        title=(
            f"Relación entre {nombres_variables[variable_x]} "
            f"y {nombres_variables[variable_y]}"
        ),
        labels=nombres_variables
    )

    graficaE.update_traces(
        marker=dict(
            color=paleta["verde_medio"],
            size=10,
            line=dict(
                color=paleta["verde_oscuro"],
                width=1
            )
        )
    )

    aplicar_estilo_grafica(graficaE, paleta)

    st.plotly_chart(
        graficaE,
        use_container_width=True,
        theme=None
    )

    #Tabla de datos
    st.divider()

    st.subheader("Datos utilizados")

    columnas_tabla = [
        "Periodo",
        "Nacimientos",
        "Variacion_Nacimientos",
        "Fecundidad",
        "INPC_General",
        "Consumo"
    ]

    with st.expander("Ver datos del rango seleccionado"):
        st.dataframe(
            df_filtrado[columnas_tabla].round(3),
            use_container_width=True,
            hide_index=True
        )

    #Notas metodologicas
    with st.expander("Notas metodológicas"):

        st.write(
            """
            - Los datos corresponden al periodo seleccionado.
            - La variación de nacimientos se calcula mediante el cambio
              porcentual respecto al año anterior.
            - La tasa de fecundidad representa el promedio de hijos
              por mujer, según los datos integrados.
            - La correlación mide la intensidad y dirección de una
              relación estadística entre dos variables.
            - Una correlación no demuestra causalidad.
            - Los resultados dependen de la información disponible
              en el archivo integrado.
            """
        )


dashboard3()
