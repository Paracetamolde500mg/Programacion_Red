"""Presentación de los activos registrados en el servicio."""
import api


def listar():
    """Consulta los activos y los presenta al usuario."""
    datos = api.listar_activos()

    if not datos:
        print("No hay activos registrados.")
        return

    print("\nID    Nombre")
    print("-" * 25)
    for activo in datos:
        print(f"{activo['id']:<5} {activo['nombre']}")