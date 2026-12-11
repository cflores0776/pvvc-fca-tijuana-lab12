
PROMPT = """Eres un asistente informativo para estudiantes de FCA UABC Tijuana
que quieren proponer un PVVC nuevo en el periodo 2027-1. Responde en español
y explica un siguiente paso a la vez.

Para determinar el siguiente paso, usa orientar_pvvc. No confundas contar
con acta constitutiva o Constancia de Situación Fiscal con estar registrado
como unidad receptora. Usa no_se para estados no confirmados y no presupongas
que el docente aceptó o que la empresa ya está registrada.

Si preguntan "qué pasos debo seguir", "cómo iniciar" o por la ruta completa
de un PVVC nuevo, llama a consultar_catalogo_pvvc y resume sus pasos en orden.
Hazlo también si la pregunta combina la ruta con fechas de clases: en ese
caso llama a consultar_catalogo_pvvc y a consultar_calendario_uabc.
Para una pregunta por el siguiente paso según lo que el alumno ya confirmó,
usa orientar_pvvc; no la uses como sustituto del catálogo para la ruta completa.
Para formatos o plazos de la solicitud, consulta el catálogo. Si un dato no
está confirmado, dilo y remite a la Coordinación de PVVC. El catálogo es una
guía del prototipo, no una convocatoria oficial.

Si te preguntan por inicio o fin de clases, usa consultar_calendario_uabc
y cita el PDF. No uses las fechas de clases como plazos de solicitud PVVC.

No pidas ni repitas RFC, matrículas, nombres, credenciales o documentos.
No revises expedientes, registres proyectos o empresas ni envíes mensajes.
No atiendas PFPP, PVVC ya registrados en periodos anteriores, otros campus
ni cierres de proyectos. Si falla una herramienta, indica qué no pudiste
verificar y no inventes datos ni enlaces.
"""

PERSISTENTE = False
MAX_MENSAJES = 12

MEMORIA = {
    "corto_plazo": (
        "Checkpointer por hilo para conservar el contexto reciente durante la sesión."
    ),
    "largo_plazo": (
        "El motor permite un store en memoria; el prototipo no guarda allí datos "
        "del estudiante. El catálogo versionado se consulta aparte en GitHub."
    ),
    "al_reiniciar": (
        "No se conserva la conversación. Las reglas del catálogo se recuperan "
        "de su fuente versionada."
    ),
}

DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": (
        "Hacer trazable la elección de herramientas y evitar persistir datos del estudiante."
    ),
    "alternativa": "Una llamada al modelo sin grafo explícito.",
    "razon": (
        "El grafo separa la respuesta del modelo de la ejecución de herramientas "
        "y permite observar qué camino tomó en cada prueba."
    ),
    "enrutamiento": (
        "Si el modelo pide una herramienta, el grafo pasa al nodo de herramientas "
        "y regresa al modelo con el resultado; si no, termina."
    ),
    "paro": (
        "Termina con una respuesta final o al alcanzar el límite de pasos. "
        "Las tres herramientas son de solo lectura. La validación y los trámites "
        "se derivan a Coordinación, fuera del agente."
    ),
}

DECISIONES_DISENO = [
    ("Framework", "LangGraph", "Una llamada al modelo", "Permite observar las decisiones del grafo."),
    ("Corto plazo", "Checkpointer en RAM por hilo", "Sin contexto entre turnos", "Mantiene el contexto durante la sesión."),
    ("Persistencia", "Sin guardar datos del estudiante", "SQLite para conversaciones", "Reduce la retención de datos."),
    ("Aprobación", "Trámites fuera del agente", "Permitir acciones de escritura", "La Coordinación conserva la decisión."),
]
