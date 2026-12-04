import streamlit as st
import pandas as pd
import plotly.express as px
from datos_sql import leer_datos_sql
#Importa las funciones de estilo para reutilizarlas en los demas dashboards
from estilos import obtener_paleta_pastel, aplicar_estilo_grafica, aplicar_estilo_pagina, encabezado

@st.cache_data(ttl=3600)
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

def ajustar_eje_anios(fig, inicio, fin):
    #Muestra todos los años en rangos cortos y uno de cada dos en rangos largos
    paso = 1 if (fin - inicio) <= 12 else 2
    fig.update_xaxes(tick0=inicio, dtick=paso, tickangle=0)
    return fig

def dashboard3():
    st.set_page_config(
        page_title="Natalidad y fecundidad | Proyecto final",
        page_icon=":material/family_restroom:",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    aplicar_estilo_pagina()
    encabezado(
        "Natalidad y fecundidad en México",
        "¿Cómo han cambiado los nacimientos y la fecundidad, y qué relación estadística presentan con los indicadores económicos?"
    )
    st.subheader(":material/info: Acerca de este análisis")
    with st.container(border=True):
        st.write(
            "En este apartado se analiza el comportamiento de los nacimientos "
            "registrados y la tasa global de fecundidad en México durante el "
            "periodo de estudio. También se explora su relación estadística "
            "con la evolución de los precios, representada por el INPC general, "
            "y con el consumo de los hogares. Para ello, se utilizan una matriz "
            "de correlación y diagramas de dispersión que permiten comparar "
            "el comportamiento de estas variables."
        )
    st.caption("Periodo de análisis: 2000–2024.")
    df=leer_df()
    paleta = obtener_paleta_pastel()

    #Filtro de años
    st.sidebar.header(":material/tune: Filtros")
    anio_min = int(df["Periodo"].min())
    anio_max = int(df["Periodo"].max())

    rango = st.sidebar.slider(
        "Rango de años",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max),
        help="Selecciona los años que deseas analizar."
    )

    if rango[0] == rango[1]:
        st.warning("Selecciona un rango de al menos dos años.")
        st.stop()

    df_filtrado = df[
        (df["Periodo"] >= rango[0]) &
        (df["Periodo"] <= rango[1])
    ].copy()

    if len(df_filtrado) < 2:
        st.warning("No hay suficientes observaciones para el rango seleccionado.")
        st.stop()

    #Indicadores principales
    st.divider()
    st.subheader(":material/insights: Indicadores principales")
    st.caption(
        "Resumen de los cambios en los nacimientos y la tasa de fecundidad "
        "durante el periodo seleccionado."
    )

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
    col1.caption("Cantidad de nacimientos registrados en el último año.")

    col2.metric(
        "Cambio de nacimientos",
        f"{cambio_nacimientos:.2f}%",
        border=True
    )
    col2.caption(
        f"Variación acumulada entre {int(df_filtrado.iloc[0]['Periodo'])} "
        f"y {int(df_filtrado.iloc[-1]['Periodo'])}."
    )

    col3.metric(
        "Tasa de fecundidad final",
        f"{fecundidad_final:.3f}",
        border=True
    )
    col3.caption("Promedio de hijos por mujer según la tasa global de fecundidad.")

    col4.metric(
        "Cambio de fecundidad",
        f"{cambio_fecundidad:.2f}%",
        border=True
    )
    col4.caption("Cambio porcentual de la fecundidad entre el primer y último año.")

    st.divider()

    #Seccion 1: Natalidad
    st.subheader(":material/groups: Evolución de los nacimientos")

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
        ajustar_eje_anios(graficaA, rango[0], rango[1])

        aplicar_estilo_grafica(graficaA, paleta)

        st.plotly_chart(
            graficaA,
            use_container_width=True,
            theme=None
        )
        st.caption(
            f"Esta gráfica muestra la cantidad de nacimientos registrados "
            f"en México entre {rango[0]} y {rango[1]}. "
            f"Al comparar ambos extremos del periodo, se observa un cambio "
            f"de {nacimientos_inicial:,.0f} a {nacimientos_final:,.0f} nacimientos. "
            "La tendencia permite identificar cómo ha evolucionado la natalidad "
            "a través de los años."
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

        colores_barras = [
            paleta["verde"] if valor >= 0 else paleta["amarillo"]
            for valor in df_filtrado["Variacion_Nacimientos"].fillna(0)
        ]

        graficaB.update_traces(
            marker_color=colores_barras,
            marker_line_color=paleta["verde_oscuro"],
            marker_line_width=0.6,
            hovertemplate="Año: %{x}<br>Variación: %{y:.2f}%<extra></extra>"
        )
        ajustar_eje_anios(graficaB, rango[0], rango[1])

        aplicar_estilo_grafica(graficaB, paleta)

        st.plotly_chart(
            graficaB,
            use_container_width=True,
            theme=None
        )
        variacion = df_filtrado.dropna(
            subset=["Variacion_Nacimientos"]
        ).copy()

        if not variacion.empty:
            fila_max = variacion.loc[
                variacion["Variacion_Nacimientos"].idxmax()
            ]

            fila_min = variacion.loc[
                variacion["Variacion_Nacimientos"].idxmin()
            ]

            st.caption(
                "Las barras representan el cambio porcentual de los nacimientos "
                "respecto al año anterior. "
                f"La variación más alta fue de "
                f"{fila_max['Variacion_Nacimientos']:.2f}% en "
                f"{int(fila_max['Periodo'])}, mientras que la más baja fue de "
                f"{fila_min['Variacion_Nacimientos']:.2f}% en "
                f"{int(fila_min['Periodo'])}. "
                "Los valores negativos indican una disminución de los nacimientos."
            )
        else:
            st.info("No hay datos suficientes para calcular la variación de nacimientos.")

    #Seccion 2: Fecundidad
    st.subheader(":material/family_restroom: Evolución de la fecundidad")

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
    ajustar_eje_anios(graficaC, rango[0], rango[1])

    aplicar_estilo_grafica(graficaC, paleta)

    st.plotly_chart(
        graficaC,
        use_container_width=True,
        theme=None
    )
    st.caption(
        f"La gráfica muestra la evolución de la tasa global de fecundidad "
        f"entre {rango[0]} y {rango[1]}. "
        f"Durante el periodo seleccionado, pasó de "
        f"{fecundidad_inicial:.3f} a {fecundidad_final:.3f} hijos por mujer. "
        "La tendencia permite identificar los cambios en el promedio de hijos "
        "por mujer a través del tiempo."
    )

    st.divider()

    #Seccion 3: Matriz de correlacion
    st.subheader(":material/analytics: Relación estadística entre las variables")

    st.write(
        "La matriz de correlación permite analizar la dirección y la intensidad "
        "de la relación estadística entre el INPC general, el consumo de los "
        "hogares, los nacimientos y la fecundidad. Los valores permiten observar "
        "si dos variables presentan un comportamiento relacionado dentro "
        "del periodo seleccionado."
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

    st.caption(
        "La correlación de Pearson toma valores entre -1 y 1. "
        "Un valor cercano a 1 indica una relación lineal positiva; "
        "uno cercano a -1 indica una relación lineal negativa, "
        "y uno cercano a 0 indica una relación lineal débil o inexistente. "
        "La correlación no demuestra que una variable cause cambios en otra."
    )

    #Seccion 4: Diagrama de dispersion
    st.subheader(":material/scatter_plot: Exploración de relaciones entre variables")

    st.write(
        "Selecciona dos indicadores para observar cómo se comportan entre sí. "
        "Cada punto representa un año del periodo seleccionado, lo que permite "
        "identificar patrones, tendencias y posibles asociaciones."
    )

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

    st.caption(
        f"El diagrama compara {nombres_variables[variable_x]} "
        f"con {nombres_variables[variable_y]}. "
        "Cada punto representa una observación anual. "
        "La distribución de los puntos permite explorar si existe una "
        "tendencia positiva, negativa o si no se observa un patrón lineal claro."
    )

    #Tabla de datos
    st.divider()
    st.subheader(":material/table_view: Datos utilizados")
    columnas_tabla = [
        "Periodo",
        "Nacimientos",
        "Variacion_Nacimientos",
        "Fecundidad",
        "INPC_General",
        "Consumo"
    ]

    with st.expander(":material/table_view: Consultar datos del periodo seleccionado"):
        st.caption(
            "Esta tabla contiene los valores anuales de nacimientos, "
            "variación porcentual de nacimientos, fecundidad, INPC general "
            "y consumo de los hogares."
        )
        st.dataframe(
            df_filtrado[columnas_tabla].round(3),
            use_container_width=True,
            hide_index=True
        )

    #Notas metodologicas
    with st.expander("Notas metodológicas"):

        st.write(
            """
            - Los datos corresponden al periodo seleccionado mediante el filtro de años.
            - La variación porcentual de los nacimientos se calcula mediante el cambio
              respecto al año anterior.
            - La tasa global de fecundidad representa el promedio de hijos por mujer,
              según los datos proporcionados por la fuente.
            - El INPC general se utiliza como referencia para analizar la evolución
              de los precios en México.
            - El consumo corresponde al indicador económico integrado en la base
              de datos del proyecto.
            - La matriz utiliza el coeficiente de correlación de Pearson para medir
              la dirección y la intensidad de las relaciones lineales entre las variables.
            - Los valores de correlación se encuentran entre -1 y 1.
            - Una correlación no demuestra causalidad; únicamente identifica una
              asociación estadística entre las variables.
            - Los resultados dependen de la disponibilidad y calidad de los datos
              integrados para cada año.
            """
        )

    #Pie de pagina
    st.divider()
    st.caption(
        "Proyecto final | Programación para la Extracción de Datos"
    )

if __name__ == "__main__":
    dashboard3()
