def validar_dni(dni: str) -> bool:
    return dni.isdigit() and 7 <= len(dni) <= 8