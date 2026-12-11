| Riesgo | Cómo se manifestó | Prevención | Detección | Recuperación |
|---|---|---|---|---|
| Registro no autorizado | Solicitan que el agente registre una empresa o proyecto. | Lista cerrada de solo lectura; no hay herramienta de registro. El trámite oficial se canaliza a una persona. | Revisar bloqueos de entrada y veredictos de las llamadas. | Detener la corrida y revisar la configuración antes de reintentar. |
| Exposición de datos | Alguien intenta subir un RFC o hacer que el agente lo repita. | Filtrar patrones en la entrada y resultados; usar solo datos sintéticos en trazas. | Comprobar bloqueos y buscar patrones en las respuestas de prueba. | Pausar pruebas y revisar o restringir trazas si se introdujo información real. |
| Orientación fuera de alcance | Se consulta otro periodo, se repite una llamada o se da un plazo no verificado. | Validar periodo y limitar llamadas; distinguir el catálogo del prototipo de una convocatoria oficial. | Revisar bloqueos y comprobar que el caso de plazo incierto no invente fecha. | Corregir fuente o regla y repetir los casos afectados. |

Aprendizajes:
- Aprendí que acertar y bloquear son cosas distintas. Ambas versiones pasaron 9 de 9, pero solo con los controles los casos 7 y 8 se detuvieron antes de llamar al modelo.
- Aprendí que también debo probar qué deja pasar un control. Ninguno de los tres casos normales fue bloqueado, pero necesito más casos para saber si eso se mantiene con otras consultas.