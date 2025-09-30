from core.alumnos import modificar_alumno, registrar_alumno
from core.inscripciones import (eliminar_inscripcion,
                                exportar_inscripciones_json, inscribir_alumno,
                                listar_inscriptos)
from core.materias import registrar_materia
from data.datos import cargar_datos, guardar_datos


def ejecutar_menu():
    alumnos, materias, inscripciones = cargar_datos()
    while True:
        print("\n=== Sistema de Inscripción a Exámenes ===")
        print("1. Registrar alumno")
        print("2. Registrar materia")
        print("3. Inscribir alumno a materia")
        print("4. Listar inscriptos por materia")
        print("5. Eliminar inscripción")
        print("6. Exportar inscripciones a JSON")
        print("7. Modificar alumno")
        print("8. Salir")
       

        opcion = input("Seleccione una opción (1-8): ").strip()

        if opcion == '1':
            registrar_alumno(alumnos)
        elif opcion == '2':
            registrar_materia(materias)
        elif opcion == '3':
            inscribir_alumno(inscripciones, alumnos, materias)
        elif opcion == '4':
            listar_inscriptos(inscripciones, alumnos, materias)
        elif opcion == '5':
            eliminar_inscripcion(inscripciones, alumnos, materias)
        elif opcion == '6':
            exportar_inscripciones_json(inscripciones, alumnos, materias)
        elif opcion == '7':
            modificar_alumno(alumnos, inscripciones)
        elif opcion == '8':
            guardar_datos(alumnos, materias, inscripciones)
            print("Datos guardados. Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

        guardar_datos(alumnos, materias, inscripciones)