def listar_gastos(gastos):
    print("\n--- LISTADO DE GASTOS ---")

    if len(gastos) == 0:
        print("No hay gastos registrados.")
    else:
        for gasto in gastos:
            print("------------------------------")
            print(f"Descripción: {gasto['descripcion']}")
            print(f"Categoría: {gasto['categoria']}")
            print(f"Valor: ${gasto['valor']:.2f}")

        print("------------------------------")

def ver_total(gastos):
    print("\n--- TOTAL GASTADO ---")

    total = 0

    for gasto in gastos:
        total += gasto["valor"]

    print(f"Gastos registrados: {len(gastos)}")
    print(f"Total gastado: ${total:.2f}")