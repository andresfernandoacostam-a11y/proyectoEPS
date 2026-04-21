import pandas as pd
notasEstudiantes = []
while True:
    print("Menu de opciones")
    print("1. Leer archivo")
    print("2. Mostrar datos")
    print("3. Eliminar datos nulos")
    print("4. Eliminar duplicados")
    print("5. Añadir columna operacion")
    print("6  Guardar archivo procesado")
    print("7. Salir")

    opcion = int(input("Elige una de las opcione"))

    if opcion == 1:
        notasEstudiantes = pd.read_excel("notas_estudiantes.xlsx")
    elif opcion == 2:
        print(notasEstudiantes)
        print(notasEstudiantes.isnull())
        print(notasEstudiantes.isnull().sum())
        print(notasEstudiantes.duplicated())
    elif opcion == 3:
        notasEstudiantes = notasEstudiantes.dropna()
    elif opcion == 4:
        notasEstudiantes = notasEstudiantes.drop_duplicates()
    elif opcion == 5:
        notasEstudiantes['ColunmaNueva'] = notasEstudiantes['Matematicas'] * 0.3
    elif opcion == 6:
        notasEstudiantes.to_excel("ArchivoProcesado.xlsx")
    elif opcion == 7:
        break
    else:
        print("Ingrese una opcion valida")