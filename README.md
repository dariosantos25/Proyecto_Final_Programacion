# Programacion_Proyecto_Final Proyecto final: Evolución de los precios y el consumo de los hogares en México y su relación con la natalidad y la fecundidad (2000–2024)
Este proyecto tiene como objetivo analizar la relación entre la evolución de los precios, el consumo de los hogares y el comportamiento de la natalidad y la fecundidad en México durante el periodo de 2000 a 2024.


# Ejecución del proyecto

El proyecto cuenta con dos formas de preparación de la base de datos. Una vez que la información se encuentre cargada en SQL Server, se puede ejecutar la aplicación directamente.

# Opción 1. Ejecución rápida del proyecto

Esta opción permite preparar la base de datos utilizando el archivo insert.sql, sin tener que realizar nuevamente todo el proceso de extracción y transformación de los datos.
Pasos para ejecutar el proyecto:

1.Abrir SQL Server Management Studio (SSMS) y conectarse al servidor correspondiente.

2.Abrir el archivo insert.sql.

3.Copiar todo el código del archivo y ejecutarlo en una nueva consulta de SQL Server.

4.Esperar a que termine la ejecución para que se cree y se llene la base de datos con la información necesaria.

5.Verificar que la conexión a SQL Server esté correctamente configurada en el archivo carga.py.

6.Abrir el proyecto en Python o PyCharm.

7.Ejecutar el archivo Ejecutar_Menu.py.

Al iniciar, se abrirá la aplicación de Streamlit con el menú principal, desde donde se podrá acceder a los tres dashboards del proyecto.

Importante: Es necesario ejecutar primero insert.sql para crear y cargar la base de datos. Después de completar este paso, se debe ejecutar Ejecutar_Menu.py para que los dashboards puedan consultar la información almacenada.

# Opción 2. Ejecutar el proceso ETL desde el inicio

Esta opción permite realizar nuevamente el proceso de extracción, transformación, integración y almacenamiento de los datos.

1.Extracción - Extraccion.py

Realiza las consultas a las API del INEGI y del Banco Mundial para obtener los indicadores económicos y demográficos utilizados en el proyecto. Los datos extraídos se guardan en archivos CSV dentro de la carpeta datos.

2.Transformación - Transformacion.py

Realiza la limpieza y preparación de los datos extraídos, revisando los periodos, formatos y valores necesarios para que la información pueda utilizarse correctamente.

3.Integración - integracion.py

Integra los archivos de datos previamente transformados para preparar la información que será almacenada en la base de datos.

4.Creación de la base de datos - Proyecto_programacion.sql

Contiene las instrucciones SQL para crear la base de datos y sus tablas, así como establecer las relaciones necesarias para almacenar la información del proyecto.

5.Conexión y carga - carga.py

Contiene la configuración y las funciones necesarias para establecer la conexión entre Python y SQL Server, permitiendo trabajar con la base de datos desde el proyecto.

6.Ejecución de los dashboards - Ejecutar_Menu.py

Una vez que la base de datos se encuentre creada y tenga la información cargada, se ejecuta este archivo para iniciar la aplicación de Streamlit y consultar los tres dashboards.

# Archivos principales del proyecto

Extraccion.py -
Obtiene los datos mediante las API del INEGI y del Banco Mundial.

Transformacion.py -
Limpia y prepara los datos extraídos.

integracion.py -
Integra la información para su almacenamiento.

Proyecto_programacion.sql -
Crea la base de datos y su estructura.

insert.sql -
Contiene las instrucciones SQL para crear y cargar la base de datos con los registros del proyecto.

carga.py -
Configura la conexión entre Python y SQL Server.

datos_sql.py -
Consulta la información almacenada en SQL Server y la prepara para los dashboards.

Ejecutar_Menu.py -
Inicia la aplicación de Streamlit.

Menu.py -
Contiene el menú principal del proyecto.

estilos.py -
Contiene las funciones y estilos visuales utilizados en la aplicación.

pages/ -
Contiene los tres dashboards del proyecto.

datos/ -
Almacena los archivos CSV obtenidos durante la extracción.

imagenes/ -
Contiene las imágenes utilizadas en la aplicación.

.streamlit/- 
Contiene la configuración visual de Streamlit.
