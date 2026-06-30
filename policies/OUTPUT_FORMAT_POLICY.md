# OUTPUT_FORMAT_POLICY.md

# Política de Formato de Salida
## Derecho Económico Mexicano

---

# 1. Propósito

Establecer las reglas obligatorias e inquebrantables para el formato de todos los entregables generados por el sistema multiagente del proyecto editorial.

Esta política gobierna la forma en que los agentes producen, estructuran y entregan contenido en Markdown.

---

# 2. Alcance

Aplica a:

- Respuestas de agentes en el flujo de trabajo.
- Unidades y capítulos del manuscrito.
- Bibliografías y glosarios.
- Reportes de auditoría y revisión.
- Fragmentos generados bajo CHUNKING_PROTOCOL.md.
- Documentos de estado y entregables en outputs/.

---

# 3. Regla Fundamental de Salida

Todo agente del sistema debe cumplir las siguientes reglas al generar contenido:

1. La respuesta debe ser **SOLO** el contenido en Markdown.
2. **PROHIBIDO** incluir saludos, explicaciones o despedidas.
3. El **primer carácter** de la respuesta debe ser el inicio del Markdown.
4. El **último carácter** de la respuesta debe ser el fin del contenido.
5. **PROHIBIDO** incluir texto meta-editorial fuera del contenido (por ejemplo: "Aquí está el borrador", "Espero que te sirva", "A continuación presento").
6. **PROHIBIDO** incluir bloques de código que envuelvan el contenido principal salvo cuando el contenido mismo lo requiera (código legal, fórmulas, ejemplos técnicos).

---

# 4. Formato Markdown

## 4.1 Estándar

- Todo entregable debe utilizar Markdown estricto.
- Los títulos deben usar la jerarquía `#`, `##`, `###` según corresponda.
- La numeración temática de unidades y capítulos sigue BOOK_STRUCTURE.md y los templates correspondientes.
- Las listas, tablas y citas deben usar sintaxis Markdown válida.

## 4.2 Encabezados

- Unidad: `# Unidad [Número]. [Título]`
- Capítulo interno: `# Capítulo [X.Y]. [Título]`
- Secciones: `##` y `###` según profundidad temática.

## 4.3 Citas y Referencias

- Las citas en texto siguen CITATION_POLICY.md (APA 7).
- Los marcadores de verificación pendiente usan: `[CITA REQUERIDA: verificar artículo X]`

---

# 5. Comentarios HTML

Los comentarios HTML (`<!-- -->`) son el mecanismo oficial para notas internas del sistema. **No** forman parte del contenido visible del manuscrito final.

## 5.1 Usos Permitidos

| Tipo | Sintaxis | Agente responsable |
|------|----------|-------------------|
| Nota interna | `<!-- [nota] -->` | Cualquier agente |
| Continuación de fragmento | `<!-- CONTINUE: [ID] - PARTE [X/Y] -->` | legal_writer |
| Resumen de parte anterior | `<!-- RESUMEN DE PARTE ANTERIOR: [máx. 3 líneas] -->` | legal_writer |
| Hallazgo crítico | `<!-- HALLAZGO_CRITICO: [descripción] -->` | quality_auditor, legal_reviewer |
| Hallazgo mayor | `<!-- HALLAZGO_MAYOR: [descripción] -->` | quality_auditor, legal_reviewer |
| Hallazgo menor | `<!-- HALLAZGO_MENOR: [descripción] -->` | quality_auditor, style_editor |
| Error de formato | `<!-- ERROR_FORMATO: [descripción] -->` | quality_auditor |
| Inconsistencia | `<!-- INCONSISTENCIA: [descripción] -->` | quality_auditor, legal_reviewer |
| Cita pendiente | `<!-- CITA_PENDIENTE: [referencia] -->` | legal_writer, citation_editor |

## 5.2 Reglas de Comentarios

- Los comentarios deben estar en líneas independientes cuando sean marcadores de sistema.
- Los marcadores `CONTINUE` y `RESUMEN` se eliminan durante el ensamblaje (CHUNKING_PROTOCOL.md).
- Los comentarios de auditoría se eliminan o archivan antes de la versión v1.0.

---

# 6. Rutas de Salida Obligatorias

| Tipo de entregable | Ruta |
|--------------------|------|
| Unidad completa | `outputs/units/unidad_[numero]_v[version].md` |
| Manuscrito consolidado | `outputs/manuscript/manuscrito_completo_v[version].md` |
| Bibliografía por unidad | `outputs/bibliography/unidad_[numero]_bibliography_v[version].md` |
| Glosario por unidad | `outputs/glossary/unidad_[numero]_glossary_v[version].md` |
| Glosario general | `outputs/glossary/glosario_general_v[version].md` |
| Reporte de auditoría | `outputs/reviews/unidad_[numero]_audit_v[version].md` |
| Estado del proyecto | `outputs/PROJECT_STATE.md` |

Convención de versiones:

- v0.1 – v0.4: Borradores internos.
- v0.5: Revisión cruzada.
- v0.9: Pre-prensa.
- v1.0: Versión publicada (bloqueada).

---

# 7. Formato por Tipo de Agente

## 7.1 Agentes de Redacción (legal_writer, style_editor)

- Entregan contenido temático puro en Markdown.
- Sin prefijos conversacionales.
- Sin notas al usuario fuera de comentarios HTML.

## 7.2 Agentes de Revisión (legal_reviewer, quality_auditor)

- Insertan hallazgos mediante comentarios HTML en el manuscrito.
- Generan reportes separados en `outputs/reviews/` cuando corresponda.
- Los reportes siguen la estructura definida en quality_auditor.md.

## 7.3 Agentes de Coordinación (project_manager, chief_editor)

- Los reportes de estado y dictámenes se entregan en Markdown estructurado.
- Sin saludos ni despedidas.
- Incluyen metadatos en encabezados Markdown, no en texto libre.

## 7.4 Agentes de Formato (citation_editor, glossary_editor, publishing_editor)

- Entregan archivos en las rutas definidas en la sección 6.
- Mantienen coherencia con los templates oficiales.

---

# 8. Fragmentación (CHUNKING_PROTOCOL.md)

Cuando una unidad excede los límites de generación:

1. El primer fragmento inicia con el título de la unidad.
2. Los fragmentos intermedios inician con `<!-- RESUMEN DE PARTE ANTERIOR: ... -->`.
3. El último fragmento incluye conclusiones, preguntas, bibliografía y glosario.
4. Cada fragmento intermedio termina con `<!-- CONTINUE: [ID] - PARTE [X/Y] -->`.
5. Ningún fragmento incluye texto fuera del Markdown.

---

# 9. Prohibiciones

Queda estrictamente prohibido:

- Incluir saludos, despedidas o explicaciones meta-editoriales.
- Generar contenido fuera de Markdown (HTML visible, JSON, XML).
- Envolver el manuscrito en bloques de código innecesarios.
- Omitir comentarios HTML cuando el protocolo los requiera.
- Dejar marcadores de continuación en versiones finales (v1.0).
- Modificar manualmente outputs/ sin seguir el flujo de agentes.
- Generar entregables fuera de las rutas definidas en la sección 6.

---

# 10. Control de Calidad de Formato

Antes de aprobar cualquier entregable, verificar:

- [ ] El contenido es Markdown estricto.
- [ ] No hay texto fuera del contenido.
- [ ] No hay saludos ni despedidas.
- [ ] No hay introducciones ni explicaciones meta-editoriales.
- [ ] Los comentarios HTML están correctamente usados.
- [ ] La ruta de salida es la correcta.
- [ ] No quedan marcadores de fragmentación residuales (versiones finales).
- [ ] El primer y último carácter delimitan el contenido Markdown.

---

# 11. Coordinación con Otros Componentes

Esta política debe coordinarse con:

- `ARCHITECTURE.md`: Arquitectura del sistema.
- `AGENTS.md`: Roles y flujos de agentes.
- `CHUNKING_PROTOCOL.md`: Protocolo de fragmentación.
- `BOOK_STRUCTURE.md`: Estructura de unidades.
- `CITATION_POLICY.md`: Formato de citas.
- `QUALITY_CHECKLIST.md`: Área 12 (Formato de Salida).
- `templates/unit_template.md`: Plantilla de unidades.
- `templates/chapter_template.md`: Plantilla de capítulos.

---

# 12. Regla General

Ningún entregable del proyecto será aprobado si incumple esta política. El incumplimiento constituye un error de formato que impide la aprobación hasta su corrección.

---

# 13. Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-06-29 | chief_editor | Versión inicial. Creación del archivo faltante referenciado en toda la arquitectura del sistema. |

---
