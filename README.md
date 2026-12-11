# Asistente de orientación para nuevos PVVC | FCA Tijuana 2027-1

## Problema
Estudiantes de FCA UABC Tijuana con una empresa en mente necesitan orientación para proponer un PVVC nuevo en el periodo 2027-1. El alumno puede confundir la documentación de la empresa con su registro como unidad receptora, o no saber cuándo buscar asesor y cuándo acudir a la Coordinación de PVVC.

## Qué hace el agente
- Determina el siguiente paso del alumno con estados declarados: documentación, problemática, aceptación del docente y registro de la empresa como unidad receptora.
- Consulta el catálogo de fuentes y entrega el enlace vigente para la solicitud inicial; si falta información, indica qué no está confirmado.
- Indica cuándo contactar a la Coordinación de PVVC para confirmar un requisito o recibir apoyo con el registro de la unidad receptora.

## Qué NO hace
- No solicita RFC, nombres, matrículas, credenciales ni documentos.
- No revisa expedientes, valida documentos, registra empresas o proyectos ni envía correos.
- No inventa plazos, formatos ni enlaces y no presenta fechas internas como oficiales.
- No atiende PFPP, otros campus, otros periodos ni el cierre del proyecto.
- No atiende PVVC, que hayan sido registrados en periodos pasados

## Instalación (paso a paso)
1. En la raíz del proyecto, usa Python 3.13 (la versión usada en Colab fue 3.13.18).
2. Crea un entorno con `python -m venv .venv` y actívalo: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows).
3. Ejecuta `python -m pip install -r requirements.txt`.
4. Copia `env_example` como `.env`. Configura tu `GEMINI_API_KEY` y, para consultar el catálogo remoto, un `GITHUB_MCP_TOKEN` propio con acceso de solo lectura al repositorio. No subas `.env`.
5. Inicia el agente con `python src/main.py`. Escribe `salir` para terminar.
6. Como prueba, pregunta: «¿Qué pasos debo seguir para proponer un PVVC nuevo en FCA Tijuana 2027-1?». La salida debe mostrar una llamada a `consultar_catalogo_pvvc`. Si el acceso al catálogo no está configurado, no des por verificada la ruta con MCP.
7. LangSmith es opcional para el arranque. Actívalo solo con datos sintéticos.

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Calendario Escolar UABC | HTTPS | Verificar el periodo de clases sin inferir el plazo PVVC. |
| GitHub MCP, repositorios de solo lectura | MCP | Leer el catálogo versionado de la ruta PVVC. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
