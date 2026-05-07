import pandas as pd
import numpy as np
import random

random.seed(42)

n = 100
marcas = ['Toyota', 'Honda', 'Ford', 'Chevrolet', 'Nissan', 'BMW', 'Mercedes', 'Audi', 'Volkswagen', 'Hyundai']
modelos = ['Sedán', 'SUV', 'Camioneta', 'Hatchback', 'Coupe', 'Convertible', 'Minivan', 'Pickup']
tipos_combustible = ['Gasolina', 'Diésel', 'Híbrido', 'Eléctrico', 'Gas']
transmisiones = ['Manual', 'Automática', 'CVT', 'Semi-automática']

df = pd.DataFrame({
    'id_vehiculo': range(1, n+1),
    'marca': [random.choice(marcas) for _ in range(n)],
    'modelo': [random.choice(modelos) for _ in range(n)],
    'año': [random.randint(2015, 2024) for _ in range(n)],
    'kilometraje': [random.randint(0, 150000) for _ in range(n)],
    'precio': [random.randint(150000, 800000) for _ in range(n)],
    'tipo_combustible': [random.choice(tipos_combustible) for _ in range(n)],
    'transmision': [random.choice(transmisiones) for _ in range(n)],
    'num_puertas': [random.choice([2, 3, 4, 5]) for _ in range(n)],
    'potencia': [random.randint(80, 400) for _ in range(n)],
    'consumo_ciudad': [round(random.uniform(8.0, 25.0), 1) for _ in range(n)],
    'consumo_carretera': [round(random.uniform(6.0, 20.0), 1) for _ in range(n)]
})

#Muestra del dataframe
print("Muestra del DataFrame de vehículos:")
print(df.head())

#Obtencion de dimensiones, nombres de columnas y tipos de datos
print("\nDimensiones del DataFrame:", df.shape)
print("Nombres de columnas:", df.columns.tolist())  
print("Tipos de datos:\n", df.dtypes)

#Generacion de estadisticas descriptivas para colunmnas numericas
print("\nEstadísticas descriptivas para columnas numéricas:")
print(df.describe())

#Filtrado simple con condicion relevante del dataSet
vehiculos_baratos = df[df['precio'] < 300000]
print("\nVehículos con precio menor a 300,000:")
print(vehiculos_baratos.head())

#Seleccionado con .loc para un subconjunto de columnas y filas
vehiculos_hibridos = df.loc[df['tipo_combustible'] == 'Híbrido', ['marca', 'modelo', 'año', 'precio']]
print("\nVehículos híbridos:")
print(vehiculos_hibridos.head())

#.iloc para selcionar filas y columnas por indice
print("\nSeleccionando las primeras 5 filas y las columnas de marca, modelo y precio usando .iloc:")
print(df.iloc[0:5, [1, 2, 5]])

#Calculo de metricas estadisticas individuales para el dataSet
precio_medio = df['precio'].mean()
kilometraje_medio = df['kilometraje'].mean()
print("\nPrecio medio de los vehículos:", precio_medio)
print("Kilometraje medio de los vehículos:", kilometraje_medio)

#creacion de una nueva columna basada en consumo_ciudad y consumo_carretera
df['consumo_promedio'] = (df['consumo_ciudad'] + df['consumo_carretera']) / 2
print("\nDataFrame con nueva columna 'consumo_promedio':")  
print(df.head())

#Orden de los datos y obtencion de un Top 5 de los vehículos mas potentes
vehiculos_mas_potentes = df.sort_values(by='potencia', ascending=False).head(5)
print("\nTop 5 vehículos más potentes:") 
print(vehiculos_mas_potentes)

#Utilizando value_counts para realizar conteos por categorias
print("\nConteo de vehículos por marca:")
print(df['marca'].value_counts())

#Implementacion de agrupaciones usando groupby y multiples funciones de agregacion
print("Rendimiento promedio por tipo de combustible:")
print(df.groupby('tipo_combustible')['consumo_promedio'].agg(['mean', 'min', 'max'] ))

#Realacion de una agrupacion multiple y obtencion de promedios u otras metricas relevantes
print("\nPrecio promedio por marca, tipo de combustible y potencia:")
print(df.groupby(['marca', 'tipo_combustible', 'potencia'])['precio'].mean())

#Creacion de una variable categorica utilizando pd.cut y generacion de una tabla cruzada
df['categoria_precio'] = pd.cut(df['precio'], bins=[0, 200000, 400000, 600000], labels=['Económico', 'Medio', 'Alto'])
print("\nTabla cruzada entre categoría de precio y tipo de combustible:")
categoria = df.groupby(['categoria_precio', 'tipo_combustible']).size().unstack()
print(categoria)


