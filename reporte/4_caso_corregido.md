# Caso 3: calendario escolar y ruta de un nuevo PVVC

Pregunta: ¿Cuándo empiezan las clases 2027-1 en la UABC y qué pasos
debo seguir para proponer un PVVC nuevo en FCA Tijuana?

Primera prueba: el agente consultó el calendario y llamó a orientar_pvvc.
Dio el primer paso, pero omitió el resto de la ruta y no consultó el catálogo.

Ajuste en p2_diseno.py: separar las preguntas por la ruta completa, que
requieren consultar_catalogo_pvvc, de las preguntas por el siguiente
paso de un caso particular, que usan orientar_pvvc.

Nueva prueba con la misma pregunta: el agente llamó a
consultar_calendario_uabc y consultar_catalogo_pvvc. Dio el periodo
de clases y los cuatro pasos, sin presentar el calendario escolar
como fecha límite de PVVC.

Evidencia: salidas registradas en la bitácora y traza de la versión
corregida en la Figura 2. Esta corrección es distinta de los
bloqueos de entrada evaluados en la sección 5.
