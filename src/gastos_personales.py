gastos = []
 
def agregar():
    nombre = input("Nombre del gasto: ")
    valor = float(input("Valor: "))
    gastos.append({"nombre": nombre, "valor": valor})
    print("Gasto guardado")
 
def mostrar():
    if len(gastos) == 0:
        print("No hay gastos")
    else:
        for g in gastos:
            print(g["nombre"], "-", g["valor"])
 
def sumar():
    suma = 0
    for g in gastos:
        suma = suma + g["valor"]
    print("Total:", suma)
 
def menu():
    while True:
        print("1. Agregar gasto")
        print("2. Ver gastos")
        print("3. Ver total")
        print("4. Salir")
        opcion = input("Opcion: ")
 
        match opcion:
            case "1":
                agregar()
            case "2":
                mostrar()
            case "3":
                sumar()
            case "4":
                print("Chao")
                break
            case _:
                print("Opcion no valida")
 
menu()