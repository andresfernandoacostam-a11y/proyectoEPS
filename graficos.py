import matplotlib.pyplot as plt
import pandas as pd

personas = pd.read_excel("PersonaEdad.xlsx")

nombres = ["Andres","Luisa","Diego","Lucia"]
edades = [21,34,26,19]
colors = ["red","blue","orange","yellow"]

#clasimicacionPorRegimen= datos.groupby("regimen").size()
genero = ["F","M"]
cantidad = [23,37]
cantidadMujeres = personas[personas["Genero"] == "F"].shape[0]
cantidadHombres = personas[personas["Genero"] == "M"].shape[0]
cantidadExcel = [cantidadMujeres,cantidadHombres]
print(cantidadMujeres)
plt.bar(personas["Nombre"],personas["Edad"],color=colors)
plt.title("Edad por persona")
plt.xlabel("Nombre")
plt.ylabel("Edades")
plt.show()

plt.plot(nombres,edades,marker="o")
plt.title("Edad por persona")
plt.xlabel("Nombre")
plt.ylabel("Edades")
plt.show()


plt.scatter(nombres,edades)
plt.title("Edad por persona")
plt.xlabel("Nombre")
plt.ylabel("Edades")
plt.show()

plt.pie(cantidad,labels=genero, startangle=90)
plt.title("Cantidad de genero por persona")
plt.axis("equal")
plt.show()



