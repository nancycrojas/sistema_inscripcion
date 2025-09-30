from utils.validaciones import validar_dni


def registrar_alumno(alumnos):
    dni = input("Ingrese DNI del alumno (7-8 dígitos): ").strip()
    if not validar_dni(dni):
        print("DNI inválido. Debe ser numérico y tener 7 u 8 dígitos.")
        return
    if dni in alumnos:
        print("Error: El DNI ya está registrado.")
        return
    nombre = input("Ingrese nombre del alumno: ").strip().upper()
    apellido = input("Ingrese apellido del alumno: ").strip().upper()
    if not nombre or not apellido:
        print("Error: Nombre y apellido no pueden estar vacíos.")
        return
    alumnos[dni] = {
        'dni': dni,
        'nombre': nombre,
        'apellido': apellido
    }
    print(f"Alumno {nombre} {apellido} registrado con éxito.")
def validar_dni(dni):
    return dni.isdigit() and len(dni) in (7, 8)


def modificar_alumno(alumnos, inscripciones):
    dni = input("Ingrese el DNI del alumno a modificar: ").strip()
    if dni not in alumnos:
        print("No se encontró ningún alumno con ese DNI.")
        return

    alumno = alumnos[dni]
    print(f"Alumno encontrado: {alumno['nombre']} {alumno['apellido']} (DNI: {alumno['dni']})")

    nuevo_nombre = input("Ingrese nuevo nombre (dejar vacío para mantener): ").strip().upper()
    nuevo_apellido = input("Ingrese nuevo apellido (dejar vacío para mantener): ").strip().upper()

    if nuevo_nombre:
        alumno["nombre"] = nuevo_nombre
    if nuevo_apellido:
        alumno["apellido"] = nuevo_apellido

    alumnos[dni] = alumno

    # ACTUALIZAR también en las inscripciones
    for materia, lista in inscripciones.items():
        for inscripto in lista:
            if inscripto["dni"] == dni:
                inscripto["nombre"] = alumno["nombre"]
                inscripto["apellido"] = alumno["apellido"]

    print("Alumno modificado con éxito y actualizado en las inscripciones.")
