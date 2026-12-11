"""Datos ficticios para el asistente de orientación PVVC, FCA Tijuana 2027-1."""

from copy import deepcopy

# None indica que ese paso aún no se ha confirmado.
CASOS_INICIALES = [
    {
        "id": "PVVC-01",
        "asunto": "Documentación sin confirmar",
        "cuerpo": "Tengo una empresa en mente, pero no sé si tiene acta o constancia.",
        "documentacion_confirmada": None,
        "problematica_identificada": None,
        "docente_acepto": None,
        "unidad_receptora_registrada": None,
    },
    {
        "id": "PVVC-02",
        "asunto": "Falta un docente asesor",
        "cuerpo": "La empresa tiene constancia y ya identificamos una problemática.",
        "documentacion_confirmada": True,
        "problematica_identificada": True,
        "docente_acepto": False,
        "unidad_receptora_registrada": None,
    },
    {
        "id": "PVVC-03",
        "asunto": "Empresa sin registro como unidad receptora",
        "cuerpo": "Confirmé los documentos y el docente aceptó. La empresa no está registrada.",
        "documentacion_confirmada": True,
        "problematica_identificada": True,
        "docente_acepto": True,
        "unidad_receptora_registrada": False,
    },
]

# Conservamos este nombre para que la ficha del cuaderno muestre los casos.
TICKETS = deepcopy(CASOS_INICIALES)


def reiniciar():
    """Restaura los casos ficticios antes de cada prueba."""
    TICKETS[:] = deepcopy(CASOS_INICIALES)
