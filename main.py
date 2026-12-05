from registro import registrar_gasto
from consultas import listar_gastos, ver_total


def menu_principal():
    gastos = []

    while True:
        print("==========================================")
        print("MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS")
        print("==========================================")
        print("1. Registrar gasto")
        print("2. Listar gastos")
        print("3. Ver total gastado")
        print("4. Salir")
        print("==========================================")

        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                registrar_gasto(gastos)

            case "2":
                listar_gastos(gastos)

            case "3":
                ver_total(gastos)

            case "4":
                print("Gracias por utilizar MiBolsillo.")
                break

            case _:
                print("Opción inválida")


menu_principal()