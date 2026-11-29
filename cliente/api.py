"""Comunicación HTTP entre el cliente y el servicio de la bitácora."""
import requests

BASE_URL = "http://localhost:5000/api"
TIMEOUT = 5


def listar_activos():
    """Devuelve la lista de activos obtenida del servicio."""
    # TODO 1: realiza una solicitud GET a /activos.
    # Usa BASE_URL y TIMEOUT, verifica la respuesta y devuelve su JSON.
    raise NotImplementedError("TODO 1: programar GET /api/activos en cliente/api.py")


def registrar_incidente(activo_id, descripcion, severidad):
    """Registra un incidente y devuelve la respuesta del servicio."""
    # TODO 2: construye un diccionario con activo_id, descripcion y severidad.
    # Envíalo como JSON mediante POST a /incidentes.
    # Usa TIMEOUT, verifica la respuesta y devuelve su JSON.
    raise NotImplementedError("TODO 2: programar POST /api/incidentes en cliente/api.py")


def resolver_incidente(incidente_id, accion_tomada):
    """Marca un incidente como resuelto y devuelve la respuesta."""
    # TODO 3: envía {"accion_tomada": accion_tomada} mediante PUT.
    # La ruta es /incidentes/<incidente_id>/resolucion.
    # Usa TIMEOUT, verifica la respuesta y devuelve su JSON.
    raise NotImplementedError(
        "TODO 3: programar PUT /api/incidentes/<id>/resolucion en cliente/api.py"
    )
