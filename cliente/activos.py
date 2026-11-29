"""Presentación de los activos registrados en el servicio."""
import api


def listar():
    """Consulta los activos y los presenta al usuario."""
    datos = api.listar_activos()

    # TODO 4: si la lista está vacía, informa que no hay activos.
    # En caso contrario, recórrela y muestra el id y el nombre de cada activo.
    # Puedes presentarlos como una tabla sencilla de texto.
    raise NotImplementedError("TODO 4: mostrar los activos en cliente/activos.py")
