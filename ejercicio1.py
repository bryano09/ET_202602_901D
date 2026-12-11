equipos={
    'ME001': ['Ecografo Digital', 'imagenologia', 'Siemens', 'avanzado', True, 'MedTech'],
    'ME002': ['Monitor ECG', 'cardiologia', 'Philips', 'intermedio', False, 'CardioSup'],
    'ME003': ['Ventilador UCI', 'neumologia', 'Drager', 'avamzado', True, 'ClinicPro'],
    'ME004': ['Tensiometro Digital', 'medicina_general', 'Omron', 'basico', False, 'MedBasic'],
    'ME005': ['Lampara Quirurgica', 'cirugia', 'Trumpf', 'avanzado', True, 'SurgEquip'],
    'ME006': ['Oximetro Portatil', 'medicina_general', 'Masimo', 'basico', False, 'MedBasic']
}
mantenimiento={
    'ME001': [250000, 3],
    'ME002': [120000, 0],
    'ME003': [380000, 2],
    'ME004': [45000, 8],
    'ME005': [290000, 1],
    'ME006': [35000, 10]
}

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

def agregar_equipo(equipos, mantenimiento, codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor, costo_revision, unidades_disponibles):
    print("a")

def unidades_area(equipos, mantenimiento, area):
    area = input("ingrese el area del equipo que busca: ").lower()
    for i in equipos:
        if area == mantenimiento[1]:
            print(mantenimiento[1])
        

        

def busqueda_precio(equipos, mantenimiento, p_min, p_max):
    while True:
        try:
            p_max=int(input("ingrese el precio maximo: "))

            if p_max < 0:
                print("precio maximo invalido")
                return
        except ValueError:
            print("ingrese un valor entero positivo")
        try:
            p_min=int(input("ingrese el precio minimo: "))

            if p_min > p_max:
                print("el preocio minimo no puede ser mayor que el precio maximo")
                return
        except ValueError:
            print("ingrese un valor entero positivo")

        

def buscar_codigo(diccionario, codigo):
    codigo=input("ingrese el codigo del producto:").strip()
    for diccionario in equipos:
         

def acualizar_pecio(mantenimiento, codigo,nuevo_precio):
    codigo=input("ingrese el codigo del equipo: ").strip()
    nuevo_precio=int(input("ingrese el nuevo precio: "))
    for i in mantenimiento:
        if codigo == [i]:
            mantenimiento[1] == nuevo_precio
    

def eliminar_equipo(equipo, mantenimiento, codigo):
    codigo=input("ingrese el codigo del equipo: ")
    for i in equipo:
        if [i] == codigo:
            del [i]
            print("equipo eliminado.")
        else:
            print("el codigo no existe")


while True:

    menu()
    opc=leer_opc()

    if opc == 1:
        unidades_area(equipos, mantenimiento, area)
    elif opc ==2:
        busqueda_precio(equipos, mantenimiento, p_min, p_max)
    elif opc ==3:
        buscar_codigo(diccionario, codigo)
        acualizar_pecio(mantenimiento, codigo,nuevo_precio)
    elif opc ==4:
        agregar_equipo(equipos, mantenimiento, codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor, costo_revision, unidades_disponibles)
    elif opc ==5:
        eliminar_equipo(equipo, mantenimiento, codigo)
    elif opc ==6:
        print("Programa finalizado.")
        break
    else:
        print("opcion no valida")
