def registrar_gasto(gastos):
    print("\n--- REGISTRAR GASTO ---")

    descripcion = input("Descripción: ")
    categoria = input("Categoría: ")
    valor = float(input("Valor: "))

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor
    }

    gastos.append(gasto)

    print(f'\nGasto "{descripcion}" registrado correctamente.')