def registrar_gasto(gastos):
    print("\n--- REGISTRAR GASTO ---")

    descripcion = input("Descripción: ")
    categoria = input("Categoría: ")

    while True:
        try:
            valor = float(input("Valor: "))

            if 0 < valor < float("inf"):
                break
            else:
                print("Error: ingrese un valor positivo y finito.")

        except ValueError:
            print("Error: debe ingresar un número válido.")

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor
    }

    gastos.append(gasto)

    print(f'Gasto "{descripcion}" registrado correctamente.')