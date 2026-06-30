# ARCHIVO 1: policies/CHUNKING_PROTOCOL.md (CORREGIDO)

PROTOCOLO DE FRAGMENTACIÓN Y CONTINUACIÓN (CHUNKING)
Sistema Multiagente - Proyecto "Derecho Económico Mexicano"

1. Propósito

Este documento establece las reglas obligatorias para fragmentar contenido extenso en unidades manejables, garantizando la continuidad, coherencia y trazabilidad durante la generación de contenido por parte de los agentes del sistema.

2. Límites de Generación

Regla Fundamental:
Ninguna respuesta generada por un agente podrá exceder:
- 3,000 palabras (aproximadamente 15,000 caracteres)
- 4,000 tokens (límite técnico del modelo)

Conversión Aproximada:
1 palabra ≈ 5 caracteres (español)
1 palabra ≈ 1.3 tokens (español)
3,000 palabras ≈ 15,000 caracteres ≈ 4,000 tokens

Activación del Protocolo:
Cuando el contenido estimado supere estos límites, el agente DEBE:
1. Detener la generación antes de alcanzar el límite.
2. Insertar el marcador de continuación obligatorio.
3. Esperar la instrucción del project_manager para continuar.

3. Marcadores de Continuación (Checkpoints)

Marcador de Final de Fragmento:
Al final de cada fragmento, el agente DEBE insertar:
<!-- CONTINUE: [ID_UNIDAD] - PARTE [X/Y] -->

Ejemplo:
<!-- CONTINUE: unidad_03 - PARTE 1/3 -->

Marcador de Inicio de Fragmento Continuo:
Al inicio del siguiente fragmento, el agente DEBE incluir:
<!-- RESUMEN DE PARTE ANTERIOR: [Máximo 3 líneas de lo escrito en la parte anterior] -->

Ejemplo:
<!-- RESUMEN DE PARTE ANTERIOR: Se desarrolló la introducción y los objetivos de la Unidad 3 sobre Derecho de la Competencia. Se inició el desarrollo temático con el concepto de mercado relevante. -->

4. División Interna (Sub-unidades)

Criterio de División:
Si una unidad completa excede los límites de generación, se dividirá en submódulos lógicos:

Ejemplo:
Unidad 3: Derecho de la Competencia
├── Unidad 3.1: Fundamentos Constitucionales
├── Unidad 3.2: Prácticas Monopólicas
├── Unidad 3.3: Concentraciones Empresariales
└── Unidad 3.4: Facultades de la COFECE

Reglas de División:
1. Cada submódulo debe ser autónomo y coherente.
2. Se debe respetar la estructura de templates/unit_template.md.
3. Cada submódulo debe incluir su propia introducción y conclusiones parciales.
4. La bibliografía y glosario se consolidan al final de todas las partes.

5. Archivo de Estado (State Manager)

Archivo Obligatorio:
El agente project_manager debe crear y mantener el archivo:
outputs/PROJECT_STATE.md

Contenido del Archivo:
Este archivo debe registrar:
1. Unidad en proceso: Identificador de la unidad actual.
2. Parte actual: Número de parte generada (X de Y).
3. Último checkpoint: ID del último marcador insertado.
4. Siguiente acción: Instrucción para continuar.
5. Conceptos clave definidos: Lista de conceptos ya explicados.
6. Casos prácticos utilizados: Lista de casos ya incluidos.
7. Abreviaturas establecidas: Lista de siglas ya definidas.
8. Tono y estilo consolidado: Notas sobre el estilo editorial.

Actualización Obligatoria:
El PROJECT_STATE.md debe actualizarse:
- Al finalizar cada parte de una unidad fragmentada.
- Al aprobar completamente una unidad.
- Al detectar inconsistencias o errores.

6. Protocolo de Continuación

Comando de Continuación:
Para generar la siguiente parte, el project_manager debe usar el comando exacto:

"Basado en el checkpoint [ID], genera la Parte [X+1] de [Y]. Retoma exactamente desde donde terminó la Parte [X], sin repetir información ni reescribir el contenido previo."

Ejemplo:
"Basado en el checkpoint unidad_03, genera la Parte 2 de 3. Retoma exactamente desde donde terminó la Parte 1, sin repetir información ni reescribir el contenido previo."

Control de Cortes:
El project_manager debe supervisar que:
1. Ningún fragmento termine a mitad de una oración.
2. Ningún fragmento termine a mitad de un párrafo.
3. El agente cierre el párrafo actual antes de insertar el marcador.
4. El marcador esté en una línea independiente.

7. Protocolo de Ensamblaje (Stitching)

Ejecución del Ensamblaje:
Una vez recibidas todas las partes de una unidad, el chief_editor debe:
1. Eliminar los marcadores <!-- CONTINUE --> y <!-- RESUMEN -->.
2. Unificar las transiciones entre partes.
3. Consolidar la bibliografía final.
4. Consolidar el glosario final.
5. Verificar coherencia global.
6. Generar el archivo unificado en outputs/units/unidad_[numero]_v[version].md

Validación Post-Ensamblaje:
Después del ensamblaje, el quality_auditor debe:
1. Verificar que no queden marcadores de continuación.
2. Confirmar que la unidad está completa.
3. Validar coherencia entre las partes unificadas.
4. Aprobar la versión final de la unidad.

8. Formato de Salida

Cumplimiento Obligatorio:
Todo fragmento generado debe cumplir estrictamente con:
policies/OUTPUT_FORMAT_POLICY.md

Reglas Específicas para Fragmentos:
1. El primer fragmento debe iniciar con el título de la unidad.
2. Los fragmentos intermedios deben iniciar con el marcador de resumen.
3. El último fragmento debe incluir conclusiones, preguntas, bibliografía y glosario.
4. Ningún fragmento debe incluir texto fuera del Markdown.

9. Gestión de Memoria

Inyección de Contexto:
Antes de iniciar la generación de cualquier parte, el project_manager debe:
1. Leer el archivo outputs/PROJECT_STATE.md.
2. Inyectar el contenido relevante en el contexto del agente generador.
3. Asegurar que el agente conozca:
   - Conceptos ya definidos.
   - Casos ya utilizados.
   - Abreviaturas establecidas.
   - Estilo consolidado.

Actualización de Memoria:
Al finalizar cada parte, el agente debe:
1. Actualizar PROJECT_STATE.md con nuevos conceptos definidos.
2. Registrar casos prácticos incluidos.
3. Actualizar la lista de abreviaturas.
4. Documentar decisiones de estilo relevantes.

10. Restricciones

Queda estrictamente prohibido:
1. Generar fragmentos que excedan los límites establecidos.
2. Omitir los marcadores de continuación.
3. Repetir contenido de partes anteriores.
4. Terminar un fragmento a mitad de oración o párrafo.
5. Modificar PROJECT_STATE.md manualmente (solo el project_manager puede hacerlo).
6. Saltar el protocolo de ensamblaje.

11. Control de Calidad

Verificación de Fragmentos:
Cada fragmento debe cumplir:
□ Respeta los límites de palabras/tokens.
□ Incluye el marcador de continuación correcto.
□ No repite contenido de partes anteriores.
□ Mantiene coherencia con el contexto global.
□ Cumple con OUTPUT_FORMAT_POLICY.md.

Verificación de Ensamblaje:
El archivo unificado debe cumplir:
□ No contiene marcadores de continuación.
□ Las transiciones entre partes son fluidas.
□ La bibliografía está consolidada.
□ El glosario está consolidado.
□ La unidad está completa según BOOK_STRUCTURE.md.

12. Registro de Cambios

Versión | Fecha | Responsable | Descripción del cambio
v1.0 | 2026-07-01 | chief_editor | Versión inicial aprobada.
v1.1 | 2026-07-01 | chief_editor | Corrección de límites de tokens (3,000 palabras / 15,000 caracteres) y nomenclatura de PROJECT_STATE.md.