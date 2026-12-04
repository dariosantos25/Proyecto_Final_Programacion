import pandas as pd
import streamlit as st

#Se reutiliza la misma conexion de carga.py
from carga import conectar

#Mismos identificadores que se usan en carga.py
COLUMNAS = {
    1: "INPC_General",
    2: "INPC_Mercancias",
    3: "INPC_Servicios",
    4: "INPC_Agropecuarios",
    5: "INPC_Energeticos_Gobierno",
    6: "Nacimientos",
    7: "Fecundidad",
    8: "Consumo",
    9: "Crecimiento_Consumo",
    10: "Consumo_Porcentaje_PIB",
}

#Une Valores con Periodos para obtener el año de cada valor
CONSULTA = """
SELECT p.Anio, v.IdIndicador, v.Valor
FROM Valores v
INNER JOIN Periodos p ON v.IdPeriodo = p.IdPeriodo
"""


def armar_tabla(filas):
    #Convierte las filas de SQL (formato largo) a una tabla con una fila por año
    #y una columna por indicador, igual que Datos_Integrados.csv
    df = pd.DataFrame(
        [tuple(fila) for fila in filas],
        columns=["Periodo", "IdIndicador", "Valor"]
    )
    #SQL Server regresa DECIMAL, que pandas lee como objeto: se pasa a decimal normalon
    df["Valor"] = df["Valor"].astype(float)
    df["Periodo"] = df["Periodo"].astype(int)

    tabla = df.pivot(index="Periodo", columns="IdIndicador", values="Valor")
    tabla = tabla.rename(columns=COLUMNAS)
    tabla.columns.name = None
    tabla = tabla.reset_index().sort_values("Periodo").reset_index(drop=True)
    return tabla


@st.cache_data(ttl=3600)
def consultar_sql():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(CONSULTA)
    filas = cursor.fetchall()
    cursor.close()
    conexion.close()
    return armar_tabla(filas)


def leer_datos_sql():
    #Funcion que usan los 3 dashboards para obtener los datos de SQL Server vaya
    try:
        df = consultar_sql()
    except Exception as error:
        st.error(
            "No se pudieron leer los datos de la base Proyecto_Programacion. "
            "Revisa que SQL Server esté encendido y que la tabla Valores "
            "tenga datos."
        )
        st.caption(f"Detalle técnico: {error}")
        st.stop()

    if df.empty:
        st.error(
            "La tabla Valores está vacía. Ejecuta carga.py para llenarla."
        )
        st.stop()

    return df
