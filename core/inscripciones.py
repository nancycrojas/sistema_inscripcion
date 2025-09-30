import json
import os
from datetime import datetime

from tabulate import tabulate


def inscribir_alumno(inscripciones, alumnos, materias):
    dni = input("Ingrese DNI del alumno: ").strip()
    if dni not in alumnos:
        print("Error: El DNI no está registrado.")
        return
        
    if not materias:
        print("\nNo hay materias disponibles. Primero debe registrar materias.")
        return    

    print("\nMaterias disponibles:")
    for i, (año, nombre) in enumerate(materias, 1):
        print(f"{i}. {nombre} (Año {año})")

    try:
        opcion = int(input("Seleccione el número de la materia: ")) - 1
        if opcion < 0 or opcion >= len(materias):
            print("Error: Opción inválida.")
            return
    except ValueError:
        print("Error: Ingrese un número válido.")
        return

    materia = materias[opcion][1]

    if materia not in inscripciones:
        inscripciones[materia] = []

    # Verificamos si ya está inscripto por DNI
    for a in inscripciones[materia]:
        if a["dni"] == dni:
            print("Error: El alumno ya está inscripto en esta materia.")
            return

    # Agregamos el objeto completo del alumno
    inscripciones[materia].append(alumnos[dni].copy())
    print(f"Alumno inscripto en {materia} con éxito.")
    
def listar_inscriptos(inscripciones, alumnos, materias):
    if not inscripciones:
        print("No hay inscripciones registradas.")
        return
    for año, nombre in sorted(materias, key=lambda x: (x[0], x[1])):
        if nombre in inscripciones:
            alumnos_materia = []
            for alumno in inscripciones[nombre]:  # alumno es dict
                alumnos_materia.append([
                    alumno.get('apellido', ''),
                    alumno.get('nombre', ''),
                    alumno.get('dni', '')
                ])
            alumnos_materia.sort(key=lambda x: (x[0], x[1]))
            print(f"\n📚 Materia: {nombre} (Año {año})")
            print(tabulate(alumnos_materia, headers=["Apellido", "Nombre", "DNI"], tablefmt="github"))


def eliminar_inscripcion(inscripciones, alumnos, materias):
    dni = input("Ingrese DNI del alumno: ").strip()
    if dni not in alumnos:
        print("Error: El DNI no está registrado.")
        return

    # Buscar en qué materias está inscripto
    materias_inscripto = []
    for año, nombre in materias:
        if nombre in inscripciones:
            for a in inscripciones[nombre]:
                if a["dni"] == dni:
                    materias_inscripto.append(nombre)
                    break  # Solo una vez por materia

    if not materias_inscripto:
        print("El alumno no está inscripto en ninguna materia.")
        return

    print("\nMaterias en las que está inscripto:")
    for i, nombre in enumerate(materias_inscripto, 1):
        print(f"{i}. {nombre}")

    try:
        opcion = int(input("Seleccione el número de la materia a eliminar: ")) - 1
        if opcion < 0 or opcion >= len(materias_inscripto):
            print("Error: Opción inválida.")
            return
    except ValueError:
        print("Error: Ingrese un número válido.")
        return

    materia = materias_inscripto[opcion]

    # Eliminar al alumno de la lista de esa materia
    inscripciones[materia] = [a for a in inscripciones[materia] if a["dni"] != dni]

    if not inscripciones[materia]:
        del inscripciones[materia]

    print(f"Inscripción en {materia} eliminada con éxito.")


def exportar_inscripciones_json(inscripciones, alumnos, materias):
    if not inscripciones:
        print("No hay inscripciones para exportar.")
        return

    print("\n=== Opciones de Exportación ===")
    print("1. Reporte completo detallado")
    print("2. Solo inscripciones por materia")
    print("3. Lista simple de alumnos por materia")

    try:
        opcion = int(input("Seleccione el tipo de reporte (1-3): "))
    except ValueError:
        print("Error: Ingrese un número válido.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if opcion == 1:
        reporte = {
            "fecha_generacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "resumen": {
                "total_alumnos": len(alumnos),
                "total_materias": len(materias),
                "total_inscripciones": sum(len(v) for v in inscripciones.values())
            },
            "materias": [],
            "alumnos_sin_inscripciones": []
        }

        inscriptos_dnis = {a["dni"] for lista in inscripciones.values() for a in lista}

        for año, nombre in sorted(materias, key=lambda x: (x[0], x[1])):
            lista = [
                {
                    "dni": a["dni"],
                    "apellido": a["apellido"],
                    "nombre": a["nombre"]
                } for a in inscripciones.get(nombre, [])
            ]
            reporte["materias"].append({
                "nombre": nombre,
                "año": año,
                "cantidad_inscriptos": len(lista),
                "alumnos": lista
            })

        for dni, datos in alumnos.items():
            if dni not in inscriptos_dnis:
                reporte["alumnos_sin_inscripciones"].append({
                    "dni": datos["dni"],
                    "apellido": datos["apellido"],
                    "nombre": datos["nombre"]
                })

        nombre_archivo = f"reporte_completo_{timestamp}.json"

    elif opcion == 2:
        reporte = {
            "fecha_generacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "materias": {}
        }
        for año, nombre in sorted(materias, key=lambda x: (x[0], x[1])):
            lista = [
                {
                    "dni": a["dni"],
                    "apellido": a["apellido"],
                    "nombre": a["nombre"]
                } for a in inscripciones.get(nombre, [])
            ]
            reporte["materias"][nombre] = {
                "año": año,
                "cantidad_inscriptos": len(lista),
                "alumnos": lista
            }

        nombre_archivo = f"inscripciones_materias_{timestamp}.json"

    elif opcion == 3:
        reporte = {
            "fecha_generacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "materias": {}
        }
        for año, nombre in sorted(materias, key=lambda x: (x[0], x[1])):
            lista = [
                f"{a['apellido']}, {a['nombre']}" for a in inscripciones.get(nombre, [])
            ]
            reporte["materias"][nombre] = {
                "año": año,
                "alumnos": sorted(lista)
            }

        nombre_archivo = f"lista_simple_{timestamp}.json"

    else:
        print("Opción inválida.")
        return

    with open(nombre_archivo, 'w', encoding='utf-8') as f:
        json.dump(reporte, f, indent=4, ensure_ascii=False)

    print(f"\n✅ Reporte exportado exitosamente como: {nombre_archivo}")
    print(f"📁 Ubicación: {os.path.abspath(nombre_archivo)}")
