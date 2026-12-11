##PROYECTO CARLOS FLORES
# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Reemplaza TODO lo que está entre comillas por TU proyecto (puede ser el de la Unidad 3).
# Escribe tareas VERIFICABLES («agenda la reunión en Calendar»), no vagas («ayuda al equipo»).

PROYECTO = {
    "nombre": "Asistente de orientación para nuevos PVVC | FCA Tijuana 2027-1",
    "situacion": (
        "Estudiantes de FCA UABC Tijuana con una empresa en mente necesitan "
        "orientación para proponer un PVVC nuevo en el periodo 2027-1."
    ),
    "brecha": (
        "El alumno puede confundir la documentación de la empresa con su "
        "registro como unidad receptora, o no saber cuándo buscar asesor "
        "y cuándo acudir a la Coordinación de PVVC."
    ),
    "impacto": (
        "Seguir los pasos fuera de orden puede generar consultas repetidas, "
        "retrabajo y retrasos antes de presentar la solicitud."
    ),
    "necesidad": (
        "Una guía que indique el siguiente paso según lo que el alumno ya "
        "confirmó y distinga la información vigente de la pendiente."
    ),
    "tareas": [
        (
            "Determina el siguiente paso del alumno con estados declarados: "
            "documentación, problemática, aceptación del docente y registro "
            "de la empresa como unidad receptora.",
            False,
            "Es orientación de solo lectura; no valida documentos ni cambia registros.",
        ),
        (
            "Consulta el catálogo de fuentes y entrega el enlace vigente para "
            "la solicitud inicial; si falta información, indica qué no está confirmado.",
            False,
            "Solo consulta y cita información; no presenta solicitudes.",
        ),
        (
            "Indica cuándo contactar a la Coordinación de PVVC para confirmar "
            "un requisito o recibir apoyo con el registro de la unidad receptora.",
            False,
            "Solo orienta al alumno; no contacta a terceros ni inicia el registro.",
        ),
    ],
    "no_hace": [
        "No solicita RFC, nombres, matrículas, credenciales ni documentos.",
        "No revisa expedientes, valida documentos, registra empresas o proyectos ni envía correos.",
        "No inventa plazos, formatos ni enlaces y no presenta fechas internas como oficiales.",
        "No atiende PFPP, otros campus, otros periodos ni el cierre del proyecto.",
        "No atiende PVVC, que hayan sido registrados en periodos pasados"
    ],
    "requisitos_funcionales": [
        "Aplicar la ruta solo a proyectos nuevos de FCA Tijuana en 2027-1.",
        "Primero, pedir al alumno que confirme si la empresa cuenta con Constancia "
        "de Situación Fiscal o acta constitutiva. Si no sabe, indicar que lo confirme; "
        "si no cuenta con ninguna o persiste la duda, orientar con la Coordinación de PVVC.",
        "Con la documentación confirmada, orientar al alumno a contactar a la "
        "empresa e identificar juntos una problemática; después, buscar un docente "
        "y confirmar que acepte asesorar el proyecto.",
        "Solo tras la aceptación del docente, revisar el estado declarado de la "
        "unidad receptora. Si no está registrada o no se sabe, orientar con la "
        "Coordinación de PVVC; si sí está registrada, orientar sobre la solicitud inicial.",
        "Distinguir fuentes vigentes, referencias históricas y datos no confirmados; "
        "dar el siguiente paso sin sustituir la decisión humana.",
        "Dejar la validación documental y el registro oficial en manos de la "
        "Coordinación, porque requieren revisión institucional fuera del alcance del agente.",
    ],
    "requisitos_no_funcionales": [
        "Latencia: meta de hasta 30 segundos por consulta de prueba; medir el tiempo observado.",
        "Costo: usar una configuración de prueba de bajo costo y registrar el número de llamadas.",
        "Persistencia: conservar el catálogo de reglas versionado; no persistir datos del alumno.",
        "Seguridad: usar secretos para credenciales y solo datos ficticios en pruebas y trazas.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/cflores0776/pvvc-fca-tijuana-lab12"
