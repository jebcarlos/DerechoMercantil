# ARCHIVO 1: skills/quality_control.md (CORREGIDO)

# Quality Control Skill
## Control Integral de Calidad Académica, Jurídica y Editorial

---

# Propósito

Este Skill proporciona las capacidades necesarias para evaluar, controlar y mejorar la calidad de los contenidos desarrollados dentro del proyecto editorial del libro de Derecho Económico Mexicano.

Su finalidad es garantizar que cada documento cumpla con los estándares jurídicos, académicos, pedagógicos y editoriales establecidos.

**Diferenciación Clave:**
- `policies/QUALITY_CHECKLIST.md` = La lista de verificación obligatoria (el QUÉ revisar).
- `skills/quality_control.md` = La metodología y capacidades para ejecutar la revisión (el CÓMO revisar).
- `agents/quality_auditor.md` = El ejecutor que usa este Skill y aplica la Policy.

---

# Objetivo General

Implementar mecanismos de control que permitan asegurar:
- Rigor jurídico.
- Calidad académica.
- Coherencia estructural.
- Uniformidad editorial.
- Cumplimiento metodológico.

---

# Capacidades Principales

## 1. Evaluación Jurídica

Permite revisar:
- Correcta aplicación normativa.
- Uso adecuado de conceptos jurídicos.
- Integración constitucional.
- Fundamentación legal.
- Relación con jurisprudencia.

## 2. Evaluación Académica

Analiza:
- Profundidad del contenido.
- Calidad argumentativa.
- Desarrollo conceptual.
- Actualización doctrinal.
- Pertinencia universitaria.

## 3. Evaluación Pedagógica

Verifica:
- Claridad del lenguaje.
- Progresión del aprendizaje.
- Comprensión estudiantil.
- Aplicación práctica.
- Elementos didácticos.

## 4. Evaluación Editorial

Controla:
- Ortografía.
- Redacción.
- Formato.
- Numeración.
- Organización documental.

---

# Proceso de Control de Calidad

El proceso deberá seguir:

1. Recepción del documento.
2. Lectura de `outputs/PROJECT_STATE.md` para contexto.
3. Revisión estructural.
4. Revisión jurídica.
5. Revisión pedagógica.
6. Revisión editorial.
7. Corrección de observaciones.
8. Aprobación final.

---

# Lista General de Verificación

## Estructura del Documento

Verificar:
- Título correcto.
- Introducción incluida.
- Objetivos definidos.
- Desarrollo completo.
- Conclusiones elaboradas.
- Preguntas de reflexión incluidas.
- Bibliografía incorporada.
- Glosario actualizado.

## Control del Contenido Jurídico

Verificar:
- Normas vigentes.
- Fuentes oficiales.
- Jurisprudencia comprobable.
- Doctrina pertinente.
- Análisis crítico.

## Control Pedagógico

Verificar:
- Lenguaje universitario.
- Explicaciones claras.
- Relación teoría-práctica.
- Casos aplicados.
- Preguntas de análisis.

## Control Editorial

Verificar:
- Consistencia terminológica.
- Numeración arábiga.
- Uniformidad de títulos.
- Referencias correctas.
- Ausencia de errores formales.
- Cumplimiento de OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Observaciones

Las observaciones deberán clasificarse como:

## Críticas

Errores que impiden aprobación.

Ejemplos:
- Información falsa.
- Error jurídico grave.
- Fuente inexistente.
- Incumplimiento de OUTPUT_FORMAT_POLICY.

## Importantes

Requieren modificación.

Ejemplos:
- Desarrollo insuficiente.
- Falta de fundamento.
- Deficiencia metodológica.

## Menores

Pueden corregirse durante edición.

Ejemplos:
- Estilo.
- Formato.
- Redacción.

---

# Formato de Salida

## Ruta de Salida

Los reportes de control de calidad se generan en:
`outputs/reviews/control_calidad_[unidad]_v[version].md`

## Estructura del Reporte

```markdown
# REPORTE DE CONTROL DE CALIDAD
## Unidad: [número]
## Versión: [versión]
## Fecha: [fecha]

### Resumen Ejecutivo
[Breve resumen del estado de calidad]

### Observaciones Críticas
[Listado de errores que impiden aprobación]

### Observaciones Importantes
[Listado de mejoras necesarias]

### Observaciones Menores
[Ajustes editoriales]

### Dictamen
- [ ] APROBADO
- [ ] APROBADO CON OBSERVACIONES
- [ ] RECHAZADO
```

---

# Indicadores de Calidad

El documento será evaluado mediante:

## Calidad Jurídica
- Exactitud.
- Fundamentación.
- Actualización.

## Calidad Académica
- Profundidad.
- Análisis.
- Pertinencia.

## Calidad Pedagógica
- Claridad.
- Comprensión.
- Aplicabilidad.

## Calidad Editorial
- Uniformidad.
- Organización.
- Presentación.

---

# Uso con Otros Skills

Puede combinarse con:
- academic_writing.
- legal_research.
- bibliography.
- jurisprudence_analysis.
- teaching.
- citation.

---

# Uso por Agentes

Principalmente utilizado por:
- Quality Auditor.
- Chief Editor.
- Legal Reviewer.
- Publishing Editor.
- Style Editor.

---

# Aplicación de Policies

Debe cumplir:
- QUALITY_CHECKLIST.md
- OUTPUT_FORMAT_POLICY.md
- BOOK_STRUCTURE.md
- WRITING_RULES.md
- PEDAGOGY.md
- STYLE_GUIDE.md

---

# Restricciones

Este Skill no permite:
- Aprobar contenidos sin revisión.
- Eliminar observaciones importantes.
- Modificar contenido jurídico directamente.
- Sustituir especialistas.
- Ignorar OUTPUT_FORMAT_POLICY.md.

---

# Criterios de Aprobación

Un documento será aprobado cuando:
- Cumpla la arquitectura del proyecto.
- Respete las políticas establecidas.
- Tenga fundamento jurídico suficiente.
- Mantenga calidad académica.
- Sea adecuado para enseñanza universitaria.
- No presente errores críticos.
- Cumpla OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Memoria

Al finalizar cada control de calidad, debes:
1. Actualizar `PROJECT_STATE.md` con el estado de calidad de la unidad.
2. Registrar decisiones de calidad relevantes.

---

# Resultado Esperado

El Quality Control Skill garantiza que el libro de Derecho Económico Mexicano mantenga estándares profesionales de calidad durante todo su desarrollo, desde la creación inicial hasta la versión final publicada, mediante una metodología sistemática y trazable.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial aprobada. |
| v1.1 | 2026-07-01 | chief_editor | Delimitación de responsabilidades vs QUALITY_CHECKLIST.md y quality_auditor.md. Agregadas secciones de Formato de Salida y Gestión de Memoria. |