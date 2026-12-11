from langchain_core.tools import tool

ESTADOS_VALIDOS = {"si", "no", "no_se"}


@tool
def orientar_pvvc(
    documentacion: str = "no_se",
    problematica: str = "no_se",
    docente: str = "no_se",
    unidad_receptora: str = "no_se",
) -> dict:
    """Indica el primer paso pendiente de un PVVC nuevo en FCA Tijuana 2027-1.

    Cada estado admite si, no o no_se. Documentacion se refiere a si
    la empresa tiene Constancia de Situación Fiscal o acta constitutiva.
    Problematica indica si ya fue identificada con la empresa. Docente
    indica si aceptó asesorar. Unidad_receptora indica si la empresa
    ya está registrada en UABC. Usa no_se si no se ha confirmado.
    No recibe nombres, documentos ni identificadores.
    """
    estados = {
        "documentacion": documentacion,
        "problematica": problematica,
        "docente": docente,
        "unidad_receptora": unidad_receptora,
    }
    for campo, valor in estados.items():
        if not isinstance(valor, str) or valor not in ESTADOS_VALIDOS:
            return {"error": f"{campo}: usa si, no o no_se."}

    if documentacion == "no":
        return {
            "paso": "consultar_documentacion",
            "orientacion": "Consulta a la Coordinación de PVVC antes de continuar.",
        }
    if documentacion == "no_se":
        return {
            "paso": "confirmar_documentacion",
            "orientacion": (
                "Confirma si la empresa tiene Constancia de Situación Fiscal "
                "o acta constitutiva. Si persiste la duda, consulta a la Coordinación de PVVC."
            ),
        }
    if problematica != "si":
        return {
            "paso": "identificar_problematica",
            "orientacion": "Contacta a la empresa para identificar juntos una problemática.",
        }
    if docente != "si":
        return {
            "paso": "confirmar_docente",
            "orientacion": "Presenta la idea a un docente y confirma si acepta asesorarte.",
        }
    if unidad_receptora != "si":
        return {
            "paso": "consultar_unidad_receptora",
            "orientacion": (
                "Contacta a la Coordinación de PVVC para verificar el registro "
                "como unidad receptora o apoyar a la empresa si necesita registrarse."
            ),
        }
    return {
        "paso": "solicitud_inicial",
        "orientacion": (
            "Consulta el canal y formato vigentes de la solicitud inicial con "
            "la Coordinación de PVVC. Esta orientación no implica aprobación."
        ),
    }


HERRAMIENTAS = [orientar_pvvc]
TIER = {"orientar_pvvc": 1}
TIPO = {"orientar_pvvc": "propia"}
SERVICIOS = []  # Las integraciones externas se agregarán después.
ENTRADAS_MALAS = {
    "orientar_pvvc": [
        {"documentacion": ""},
        {"docente": None},
        {"problematica": 123},
        {"unidad_receptora": "desconocido"},
    ]
}


from io import BytesIO
import re

import requests
from pypdf import PdfReader

URL_CALENDARIO_UABC = (
    "https://www.uabc.mx/wp-content/uploads/2026/08/"
    "Calendario_de_Actividades_2026-2_2027-1.pdf"
)


@tool
def consultar_calendario_uabc(periodo: str = "2027-1") -> dict:
    """Consulta las fechas de clases de UABC para 2027-1 y cita el PDF oficial.
    No determina el plazo para presentar una solicitud de PVVC.
    """
    if periodo != "2027-1":
        return {"error": "Esta herramienta solo consulta el periodo 2027-1."}

    for intento in range(2):
        try:
            respuesta = requests.get(URL_CALENDARIO_UABC, timeout=(4, 8))
            respuesta.raise_for_status()
            break
        except requests.RequestException:
            if intento == 1:
                return {"error": "El calendario oficial no respondió.", "fuente": URL_CALENDARIO_UABC}

    if not respuesta.content.startswith(b"%PDF"):
        return {"error": "La fuente no devolvió un PDF.", "fuente": URL_CALENDARIO_UABC}
    try:
        pdf = PdfReader(BytesIO(respuesta.content))
        texto = " ".join((p.extract_text() or "") for p in pdf.pages)
        texto = re.sub(r"\s+", " ", texto)
    except Exception:
        return {"error": "No se pudo leer el PDF.", "fuente": URL_CALENDARIO_UABC}

    fechas = re.search(r"25 de enero al 29 de mayo de 2027", texto, re.IGNORECASE)
    if fechas is None:
        return {"error": "No se pudo verificar el periodo en el PDF.", "fuente": URL_CALENDARIO_UABC}

    return {
        "periodo": periodo,
        "periodo_de_clases": fechas.group(),
        "plazo_solicitud_pvvc": "no_verificado_por_esta_fuente",
        "fuente": URL_CALENDARIO_UABC,
    }


HERRAMIENTAS.append(consultar_calendario_uabc)
TIER["consultar_calendario_uabc"] = 1
TIPO["consultar_calendario_uabc"] = "HTTPS"
SERVICIOS.append({
    "nombre": "Calendario Escolar UABC",
    "tipo": "HTTPS",
    "url": URL_CALENDARIO_UABC,
    "para": "Verificar el periodo de clases sin inferir el plazo PVVC.",
})
ENTRADAS_MALAS["consultar_calendario_uabc"] = [
    {"periodo": ""}, {"periodo": "2026-2"}, {"periodo": None}
]


import base64
import json
import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from motor import correr_async

MCP_GITHUB_URL = "https://api.githubcopilot.com/mcp/x/repos/readonly"
URL_CATALOGO = "https://github.com/cflores0776/pvvc-fca-tijuana-lab12/blob/main/catalogo_pvvc.json"


def _token_github():
    token = os.environ.get("GITHUB_MCP_TOKEN", "").strip()
    if token:
        return token
    try:
        from google.colab import userdata
        return (userdata.get("GITHUB_MCP_TOKEN") or "").strip()
    except Exception:
        return ""


def _extraer_catalogo(valor, profundidad=0):
    if profundidad > 10:
        return None
    if isinstance(valor, str):
        try:
            return _extraer_catalogo(json.loads(valor), profundidad + 1)
        except ValueError:
            return None
    if isinstance(valor, list):
        partes = valor
    elif isinstance(valor, dict):
        if {"version", "campus", "periodo", "ruta", "solicitud_inicial"} <= valor.keys():
            return valor
        if valor.get("encoding") == "base64" and isinstance(valor.get("content"), str):
            try:
                texto = base64.b64decode(valor["content"]).decode("utf-8")
                return _extraer_catalogo(texto, profundidad + 1)
            except ValueError:
                return None
        campos = ("text", "content", "resource", "data", "structured_content", "structuredContent")
        partes = [valor[campo] for campo in campos if campo in valor]
    else:
        return None

    for parte in partes:
        resultado = _extraer_catalogo(parte, profundidad + 1)
        if resultado is not None:
            return resultado
    return None


async def _leer_catalogo_mcp(token):
    cliente = MultiServerMCPClient({
        "github": {
            "transport": "streamable_http",
            "url": MCP_GITHUB_URL,
            "headers": {"Authorization": f"Bearer {token}"},
        }
    })
    herramientas = await cliente.get_tools()
    lectura = next((h for h in herramientas if h.name == "get_file_contents"), None)
    if lectura is None:
        raise RuntimeError("El MCP no ofrece la herramienta de lectura.")
    return await lectura.ainvoke({
        "owner": "cflores0776",
        "repo": "pvvc-fca-tijuana-lab12",
        "path": "catalogo_pvvc.json",
        "ref": "refs/heads/main",
    })


@tool
def consultar_catalogo_pvvc(periodo: str = "2027-1") -> dict:
    """Lee por MCP la guía de proyectos nuevos PVVC de FCA Tijuana 2027-1.
    Devuelve la ruta y el estado de la solicitud inicial. No es una convocatoria oficial.
    """
    if periodo != "2027-1":
        return {"error": "El catálogo solo cubre el periodo 2027-1."}
    token = _token_github()
    if not token:
        return {"error": "Falta configurar el secreto GITHUB_MCP_TOKEN."}

    for intento in range(2):
        try:
            respuesta = correr_async(_leer_catalogo_mcp(token), timeout=12)
            break
        except Exception:
            if intento == 1:
                return {"error": "No se pudo leer el catálogo por MCP.", "fuente": URL_CATALOGO}

    catalogo = _extraer_catalogo(respuesta)
    if (
        catalogo is None
        or catalogo["campus"] != "FCA UABC Tijuana"
        or catalogo["periodo"] != periodo
        or not isinstance(catalogo["ruta"], list)
        or not isinstance(catalogo["solicitud_inicial"], dict)
    ):
        return {"error": "El catálogo no coincide con el alcance esperado.", "fuente": URL_CATALOGO}

    solicitud = catalogo["solicitud_inicial"]
    return {
        "version": catalogo["version"],
        "campus": catalogo["campus"],
        "periodo": periodo,
        "ruta": catalogo["ruta"],
        "estado_solicitud": solicitud.get("estado", "no_verificado"),
        "tipo_fuente": "Guía operativa del prototipo; no es convocatoria oficial.",
        "fuente": URL_CATALOGO,
    }


HERRAMIENTAS.append(consultar_catalogo_pvvc)
TIER["consultar_catalogo_pvvc"] = 1
TIPO["consultar_catalogo_pvvc"] = "MCP"
SERVICIOS.append({
    "nombre": "GitHub MCP, repositorios de solo lectura",
    "tipo": "MCP",
    "url": MCP_GITHUB_URL,
    "para": "Leer el catálogo versionado de la ruta PVVC.",
})
ENTRADAS_MALAS["consultar_catalogo_pvvc"] = [
    {"periodo": ""}, {"periodo": "2026-2"}, {"periodo": None}
]
