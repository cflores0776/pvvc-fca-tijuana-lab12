| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | Una llamada al modelo | Permite observar las decisiones del grafo. |
| Corto plazo | Checkpointer en RAM por hilo | Sin contexto entre turnos | Mantiene el contexto durante la sesión. |
| Persistencia | Sin guardar datos del estudiante | SQLite para conversaciones | Reduce la retención de datos. |
| Aprobación | Trámites fuera del agente | Permitir acciones de escritura | La Coordinación conserva la decisión. |