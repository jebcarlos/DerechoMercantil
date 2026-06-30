# ARCHIVO 3: policies/QUALITY_CHECKLIST.md (CREADO)

# Lista de Verificación de Calidad
## Sistema Multiagente - Proyecto "Derecho Económico Mexicano"

---

# Propósito

Este documento establece la lista obligatoria de verificación que el quality_auditor debe ejecutar para cada unidad antes de su aprobación final. Define QUÉ se debe revisar.

**Diferenciación Clave:**
- policies/QUALITY_CHECKLIST.md = La lista de verificación obligatoria (el QUÉ revisar).
- skills/quality_control.md = La metodología y capacidades para ejecutar la revisión (el CÓMO revisar).
- agents/quality_auditor.md = El ejecutor que usa el Skill y aplica esta Policy.

---

# Objetivo

Garantizar que cada unidad del libro cumpla con los estándares mínimos de calidad jurídica, académica, pedagógica y editorial antes de ser aprobada para publicación.

---

# Responsable

Esta lista de verificación es ejecutada exclusivamente por agents/quality_auditor.md.

---

# Área 1: Estructura

Verificar:

- [ ] Tiene identificación de unidad (número, título, palabras clave).
- [ ] Tiene introducción.
- [ ] Tiene objetivos de aprendizaje (general y específicos).
- [ ] Tiene desarrollo temático completo.
- [ ] Utiliza numeración arábiga.
- [ ] Tiene marco conceptual.
- [ ] Tiene marco jurídico.
- [ ] Tiene marco internacional (cuando corresponda).
- [ ] Tiene análisis doctrinal.
- [ ] Tiene análisis jurisprudencial.
- [ ] Tiene al menos 1 caso práctico.
- [ ] Tiene conclusiones.
- [ ] Tiene exactamente 6 preguntas de reflexión.
- [ ] Tiene bibliografía.
- [ ] Tiene glosario.
- [ ] Cumple con BOOK_STRUCTURE.md.

---

# Área 2: Contenido Jurídico

Verificar:

- [ ] Las normas citadas existen y están vigentes.
- [ ] Los artículos constitucionales son correctos.
- [ ] La jurisprudencia citada es verificable.
- [ ] La doctrina citada es real y pertinente.
- [ ] No hay alucinaciones jurídicas.
- [ ] Las interpretaciones son correctas.
- [ ] Los conceptos jurídicos están bien definidos.
- [ ] No se citan normas derogadas como vigentes.

---

# Área 3: Marco Jurídico Mexicano

Verificar:

- [ ] Se analizan los artículos constitucionales relevantes (25, 26, 27, 28).
- [ ] Se identifica la legislación federal aplicable.
- [ ] Se mencionan las instituciones competentes.
- [ ] Se integra la regulación administrativa.
- [ ] Se cumple con MEXICAN_LEGAL_FRAMEWORK.md.

---

# Área 4: Derecho Internacional

Verificar:

- [ ] Se incorporan tratados internacionales cuando corresponda.
- [ ] Se mencionan organismos internacionales relevantes.
- [ ] Se aplica derecho comparado cuando es pertinente.
- [ ] Se cumple con INTERNATIONAL_FRAMEWORK.md.

---

# Área 5: Jurisprudencia

Verificar:

- [ ] Se cita jurisprudencia de la SCJN.
- [ ] Los números de registro son verificables.
- [ ] Las fechas son correctas.
- [ ] Se aplica el criterio al tema tratado.
- [ ] Se cumple con JURISPRUDENCE_POLICY.md.

---

# Área 6: Doctrina

Verificar:

- [ ] Se citan autores reconocidos.
- [ ] Las obras son verificables.
- [ ] Las ideas están correctamente atribuidas.
- [ ] Se incluyen posiciones diversas.
- [ ] Se relaciona con el contexto mexicano.

---

# Área 7: Calidad Pedagógica

Verificar:

- [ ] El lenguaje es universitario.
- [ ] Las explicaciones son claras.
- [ ] Existe progresión lógica.
- [ ] Se relaciona teoría y práctica.
- [ ] Se fomenta el pensamiento crítico.
- [ ] Se cumple con PEDAGOGY.md.

---

# Área 8: Preguntas de Reflexión

Verificar:

- [ ] Existe 1 pregunta detonadora.
- [ ] Existen 5 preguntas fundamentales.
- [ ] Total: exactamente 6 preguntas.
- [ ] Las preguntas promueven análisis, no memorización.
- [ ] Las preguntas están relacionadas con el contenido.

---

# Área 9: Bibliografía

Verificar:

- [ ] Todas las citas en el texto tienen su referencia.
- [ ] Todas las referencias están citadas en el texto.
- [ ] El formato es APA 7.
- [ ] Las fuentes son verificables.
- [ ] No hay duplicidades.
- [ ] Se cumple con CITATION_POLICY.md.

---

# Área 10: Glosario

Verificar:

- [ ] Se incluyen los términos clave.
- [ ] Las definiciones son precisas.
- [ ] Existe uniformidad terminológica.
- [ ] Se cumplen GLOSSARY_RULES.md.

---

# Área 11: Calidad Editorial

Verificar:

- [ ] La redacción es uniforme.
- [ ] No hay errores ortográficos.
- [ ] La terminología es consistente.
- [ ] Las siglas están bien utilizadas.
- [ ] Se cumple con STYLE_GUIDE.md.

---

# Área 12: Formato de Salida

Verificar:

- [ ] El contenido es Markdown estricto.
- [ ] No hay texto fuera del contenido.
- [ ] No hay saludos ni despedidas.
- [ ] No hay introducciones ni explicaciones.
- [ ] Los comentarios HTML están correctamente usados.
- [ ] Se cumple con OUTPUT_FORMAT_POLICY.md.

---

# Área 13: Fragmentación

Verificar (si la unidad fue fragmentada):

- [ ] No quedan marcadores de continuación residuales.
- [ ] Las transiciones entre partes son fluidas.
- [ ] No se repite contenido entre partes.
- [ ] La bibliografía está consolidada.
- [ ] El glosario está consolidado.
- [ ] Se cumple con CHUNKING_PROTOCOL.md.

---

# Área 14: Tecnología

Verificar (cuando corresponda):

- [ ] Se integra la dimensión tecnológica.
- [ ] Se analiza el impacto de la economía digital.
- [ ] Se mencionan regulaciones tecnológicas.

---

# Clasificación de Errores

## Error Crítico

Impide la aprobación. El documento debe regresar al agente responsable.

Ejemplos:
- Error jurídico grave.
- Fuente inexistente.
- Alucinación jurídica.
- Incumplimiento de OUTPUT_FORMAT_POLICY.
- Sección obligatoria faltante.

## Error Mayor

Requiere corrección antes de continuar.

Ejemplos:
- Desarrollo incompleto.
- Falta de fundamentos.
- Deficiencias pedagógicas.
- Inconsistencias entre secciones.

## Error Menor

Puede corregirse en revisión editorial.

Ejemplos:
- Ajustes de estilo.
- Formato menor.
- Redacción.
- Ortografía.

---

# Criterios de Aprobación Final

Una unidad será aprobada ÚNICAMENTE cuando:

1. No existan errores críticos.
2. No existan errores mayores sin resolver.
3. Se cumplan las 14 áreas de verificación.
4. El quality_auditor emita dictamen APROBADO.
5. El PROJECT_STATE.md esté actualizado.

---

# Protocolo de Re-auditoría

Después de correcciones:

1. Recibir la versión corregida.
2. Re-auditar SOLO los puntos que fueron marcados como errores.
3. Verificar que todos los errores críticos hayan sido atendidos.
4. Si todos están resueltos, emitir dictamen final APROBADO.
5. Si persisten errores críticos, regresar con dictamen RECHAZADO.

---

# Auditoría de Unidades Fragmentadas

Cuando una unidad esté dividida en múltiples partes:

1. Auditar cada parte individualmente.
2. Verificar que los marcadores estén correctos.
3. Después del ensamblaje, auditar la unidad completa.
4. Verificar coherencia entre partes unificadas.
5. Confirmar que no queden marcadores residuales.

---

# Formato de Salida

Los reportes de auditoría se generan en:

outputs/reviews/unidad_[numero]_audit_v[version].md

Todo reporte debe cumplir con OUTPUT_FORMAT_POLICY.md.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial aprobada. |