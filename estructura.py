import pandas as pd 
  
datosExcel = pd.read_excel("notas_estudiantes.xlsx")
print("Promedio biologia")
print(datosExcel["Biologia"].mean())
semana = ['Lunes','Martes','Miercoles','Jueves','Viernes']
print(semana[0])
print(semana[0:3])

for dia in semana:
    print(dia)

notasEstudiante = [3,2,4,2,1.8,2.7]
sumatoria = 0

for nota in notasEstudiante:
    ponderado = nota * 0.2
    print(ponderado)
    sumatoria = sumatoria + ponderado 

print(sumatoria)
personas = {
   "Nombre":["Jorge","Ana","Diego"],
   "Identificacion": ["1057","234","567"],
   "Edad": [31,28,25]
}

datosPersona = pd.DataFrame(personas)
print(datosPersona)
print("Promedio edad: ")
print(datosPersona["Edad"].mean())
print(datosPersona.keys())
print(datosPersona.dtypes)