import streamlit as st
import pandas as pd
st.title("Conjuntos de datos")
st.header("Vehículos Eléctricos")
tabla1=pd.read_csv("Electric_Vehicle_Population.csv")
st.dataframe(tabla1.head())
st.subheader("Dimensiones")
filas, columnas = tabla1.shape
st.write("Filas",filas)
st.write("Columnas", columnas)
st.subheader("Lista de columnas")
tabla1.columns
st.subheader("Primeras filas")
st.dataframe(tabla1.head(6))
st.subheader("Estadísticas generales")
st.write(tabla1.describe())

st.subheader("Agregar vehículo")
tabla_simple = tabla1[["Model Year", "Electric_Range", "Base_MSRP"]]
anio = st.number_input("Año del modelo")
rango = st.number_input("Rango eléctrico")
precio = st.number_input("Precio base")
if st.button("Agregar vehículo"):
    nueva_fila = [anio, rango, precio]
    tabla_simple.loc[len(tabla_simple)] = nueva_fila
    st.success("Vehículo agregado")
else:
    st.warning("Por favor ingresa datos válidos.")
st.dataframe(tabla_simple)

st.subheader("Busqueda")
st.markdown(''' **Filtración de automoviles por año** :red_car: ''')
modelo=st.number_input("Ingrese un año",min_value=2000,max_value=2025)
filtroM=tabla1[tabla1["Model Year"]<modelo]
st.dataframe(filtroM)
st.markdown(''' **Filtración de automoviles por precio** :heavy_dollar_sign: ''')
precios=st.number_input("Ingrese el precio",min_value=0.00,max_value=845000.00)
filtroP=tabla1[tabla1["Base_MSRP"]<modelo]
st.dataframe(filtroP)

st.header("Gimnasio")
tabla2=pd.read_csv("GymExerciseTracking.csv")
st.dataframe(tabla2.head())
st.subheader("Dimensiones")
filas, columnas = tabla2.shape
st.write("Filas",filas)
st.write("Columnas", columnas)
st.subheader("Lista de columnas")
tabla1.columns
st.subheader("Primeras filas")
st.dataframe(tabla2.head(6))
st.subheader("Estadísticas generales")
st.write(tabla2.describe())

st.header("Video juegos")
tabla3=pd.read_csv("steam_store_data_2024.csv")
st.dataframe(tabla3.head())
st.subheader("Dimensiones")
filas, columnas = tabla3.shape
st.write("Filas",filas)
st.write("Columnas", columnas)
st.subheader("Lista de columnas")
tabla1.columns
st.subheader("Primeras filas")
st.dataframe(tabla3.head(6))
st.subheader("Estadísticas generales")
st.write(tabla3.describe())

st.subheader("Agregar videojuego")
tabla_simple2 = tabla3[["title", "description", "price", "salePercentage", "recentReviews","allReviews"]]
titulo=st.text_input("Nombre del juego")
descripcion=st.text_input("Breve descripción del juego")
precio2 = st.number_input("Precio del juego")
porcentaje=st.number_input("Ingrece e procentaje de ventas del juego")
reviews=st.text_input("Escriba una review del juego")
all_review=st.text_input("Escrib su opinión general del juego")
descuento_texto = f"-{int(porcentaje)}%"
if st.button("Agregar juego"):
    nueva_fila = [titulo,descripcion,precio2,descuento_texto,reviews,all_review]
    tabla_simple2.loc[len(tabla_simple2)] = nueva_fila
    st.success("Juego agregado")
else:
    st.warning("Por favor ingresa datos válidos.")
st.dataframe(tabla_simple2)

st.header("Netflix")
tabla4=pd.read_csv("netflix_titles.csv")
st.dataframe(tabla4.head())
st.subheader("Dimensiones")
filas, columnas = tabla4.shape
st.write("Filas",filas)
st.write("Columnas", columnas)
st.subheader("Lista de columnas")
tabla1.columns
st.subheader("Primeras filas")
st.dataframe(tabla4.head(6))
st.subheader("Estadísticas generales")
st.write(tabla4.describe())

