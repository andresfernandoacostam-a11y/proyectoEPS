import pandas as pd

notas = pd.read_excel("notas_estudiantes.xlsx")

print(notas)

print(notas.describe())

print("promedio de matematicas: ",notas["Matematicas"].mean())

print("desviacion estandar de biologia: ",notas["Biologia"].std())
