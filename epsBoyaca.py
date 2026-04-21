import pandas as pd

eps =pd.read_excel("EPS BOYACA.xlsx")

print(eps)




#eps.to_excel("epsBoyaca.xlsx")



agrupacion = eps.groupby('regimen')['total'].agg(['count','sum'])
               
print(agrupacion)

while True:
    print("Menu de procesamiento")
    print("1. Mostrar datos")
    print("2. Eliminar datos nulos")
    print("3. Generar archivo excel con datos procesados")
    print("4. Generar archivo json con datos procesados")
    print("5. Generar archivo csv con datos procesados")
    print("6. Generar archivo xml con datos procesados")
    print("7. Salir")


    opcion = int(input("Seleccione la opcion deseada:"))

    if opcion == 1:
        print(eps)
        print("Datos estadisticos")
        print(eps.describe())
    elif opcion == 2:
        datos = eps.dropna()
    elif opcion == 3:
        datos = eps.drop_duplicates()
    elif opcion == 4:
        datos.to_excel("epsBoyaca.xlsx")
    elif opcion == 5:
        datos.to_json("epsBoyaca.json")        
    elif opcion == 6:
        datos.to_csv("epsBoyaca.csv")
    elif opcion == 7:
        datos.to_xml("epsBoyaca.xml")
    elif opcion == 8:
         break
    else:
        print("Elija una opción correcta")


