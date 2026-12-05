def menu_principal():
    while True:
        print("==========================================")
        print("MIBOLSILLO - FONDO DE EMPLEADOS SEPARADOS")
        print("==========================================")
        print("1. Registrar gasto")
        print("2. Listar gastos")
        print("3. Ver total gastado")
        print("4. Salir")
        print("==========================================")

        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                print("Funcionalidad pendiente")
            case "2":
                print("Funcionalidad pendiente")
            case "3":
                print("Funcionalidad pendiente")
            case "4":
                break
            case _:
                print("Opción inválida")


menu_principal()