import pandas as pd

datos = pd.read_excel("principales eps.xlsx")

print(datos)

print(datos.describe())

print("promedio de duitama: ",datos["duitama"].mean())
