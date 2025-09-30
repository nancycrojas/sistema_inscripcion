def registrar_materia(materias):
    try:
        año = int(input("Ingrese el año de la materia (1-2): "))
        if año < 1 or año > 2:
            print("Error: El año debe estar entre 1 y 2.")
            return
    except ValueError:
        print("Error: El año debe ser un número entero.")
        return
    nombre = input("Ingrese el nombre de la materia: ").strip().upper()
    if not nombre:
        print("Error: El nombre de la materia no puede estar vacío.")
        return
    if (año, nombre) in materias:
        print("Error: La materia ya está registrada.")
        return
    materias.append((año, nombre))
    print(f"Materia {nombre} (Año {año}) registrada con éxito.")