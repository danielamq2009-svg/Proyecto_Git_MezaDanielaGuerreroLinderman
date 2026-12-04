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
        