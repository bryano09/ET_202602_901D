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
    area = input("ingrese el area del equipo que busca: ")
    for i in len(equipos):
        if

        

def busqueda_precio(equipos, mantenimiento, p_min, p_max):
    print("a")

def buscar_codigo(diccionario, codigo):
    print("a")

def acualizar_pecio(mantenimiento, codigo,nuevo_precio):
    print("a")

def eliminar_equipo(equipo, mantenimiento, codigo):
    print("a")


opc=leer_opc()
while True:
    if opc == 1:
        unidades_area(equipos, mantenimiento, area)
    elif opc ==2:
        busqueda_precio(equipos, mantenimiento, p_min, p_max)
    elif opc ==3:
        buscar_codigo()
        acualizar_pecio(mantenimiento, codigo,nuevo_precio)
    elif opc ==4:
        agregar_equipo(equipos, mantenimiento, codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor, costo_revision, unidades_disponibles)
    elif opc ==5:
        eliminar_equipo(equipo, mantenimiento, codigo)
