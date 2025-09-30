import json
import os

from data.constantes import DATA_FILE, Alumnos, Inscripciones, Materias


def cargar_datos():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                data = json.load(file)
                return (
                    data.get('alumnos', {}),
                    [(m['año'], m['nombre']) for m in data.get('materias', [])],
                    data.get('inscripciones', {})
                )
        except json.JSONDecodeError:
            print("Error al leer el archivo JSON. Inicializando datos vacíos.")
    return {}, [], {}

def guardar_datos(alumnos: Alumnos, materias: Materias, inscripciones: Inscripciones):
    data = {
        'alumnos': alumnos,
        'materias': [{'año': año, 'nombre': nombre} for año, nombre in materias],
        'inscripciones': inscripciones
    }
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)