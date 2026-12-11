equipos={}
mantenimiento={}

def menu():
    print("========== MENU PRINCIPAL ==========")
    print("1. Unidades por area")
    print("2. Busqueda de equipos por rango de precio")
    print("3. Actualizar precio de equipo")
    print("4. Agregar equipo")
    print("5. Eliminar equipo")
    print("6. Salir")

def leer_opc():
    while True:
        try:
            opc=int(input("ingrese la opccion que desea: "))
            if opc < 1 or opc > 6:
                print("Ingrese una opcion entre 1 a 6.")
                continue
            return opc
        except ValueError:
            print("Debe seleccionar una opcion valida")
