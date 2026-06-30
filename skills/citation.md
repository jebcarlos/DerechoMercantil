# ARCHIVO 4: skills/citation.md (CREADO)

# Citation Skill
## Gestión de Citas y Referencias Bibliográficas

---

# Propósito

Este Skill proporciona las capacidades necesarias para gestionar, normalizar y verificar citas y referencias bibliográficas utilizadas en el libro de Derecho Económico Mexicano.

Su finalidad es garantizar que toda afirmación jurídica, doctrinal, jurisprudencial o técnica se encuentre debidamente sustentada mediante fuentes oficiales, verificables y correctamente formateadas.

**Diferenciación Clave:**
- `skills/citation.md` = Metodología para gestionar citas (CÓMO administrarlas).
- `policies/CITATION_POLICY.md` = Reglas para citar (QUÉ y CÓMO citar).
- `agents/citation_editor.md` = Ejecutor que usa este Skill y aplica la Policy.

---

# Objetivo General

Implementar un sistema de gestión de citas que permita:
- Identificar afirmaciones que requieren cita.
- Localizar fuentes apropiadas.
- Normalizar el formato de citas.
- Verificar la existencia de fuentes.
- Mantener consistencia en toda la obra.

---

# Capacidades Principales

## 1. Identificación de Necesidades de Citación

Permite detectar afirmaciones que requieren respaldo:
- Conceptos jurídicos.
- Datos normativos.
- Criterios jurisprudenciales.
- Posiciones doctrinales.
- Datos estadísticos.
- Referencias históricas.

## 2. Normalización de Formato

Permite aplicar formatos específicos:

### Citas de Legislación
```
Constitución Política de los Estados Unidos Mexicanos [artículo].
Ley Federal de Competencia Económica [artículo].
```

### Citas de Jurisprudencia
```
Suprema Corte de Justicia de la Nación, [tipo de criterio], [número de registro], [fecha].
```

### Citas Doctrinales
```
Apellido, Inicial del nombre. (Año). Título de la obra. Editorial.
```

### Citas de Tratados
```
[Nombre del tratado], [artículo], [fecha de entrada en vigor].
```

## 3. Verificación de Fuentes

Permite comprobar:
- Existencia de la fuente.
- Vigencia normativa.
- Autenticidad del documento.
- Correspondencia con la cita.

## 4. Gestión de Bibliografía

Permite:
- Consolidar referencias por unidad.
- Eliminar duplicidades.
- Ordenar alfabéticamente.
- Vincular citas con bibliografía.

---

# Metodología de Gestión de Citas

El proceso deberá seguir:

1. **Identificación de Citas**
   - Detectar afirmaciones que requieren respaldo.
   - Clasificar por tipo de fuente.
   - Registrar ubicación en el texto.

2. **Búsqueda de Fuentes**
   - Localizar fuente oficial.
   - Verificar existencia.
   - Confirmar vigencia.

3. **Normalización**
   - Aplicar formato según tipo de fuente.
   - Incluir todos los datos requeridos.
   - Mantener uniformidad.

4. **Inserción en el Texto**
   - Colocar cita en el lugar apropiado.
   - Vincular con bibliografía.
   - Verificar correspondencia.

5. **Consolidación Bibliográfica**
   - Agrupar referencias por unidad.
   - Ordenar alfabéticamente.
   - Eliminar duplicidades.

---

# Tipos de Citas

## Citas Textuales Cortas
Menos de 40 palabras, entre comillas dentro del párrafo.

## Citas Textuales Largas
Más de 40 palabras, en bloque separado con sangría.

## Citas Parafraseadas
Con referencia al autor pero sin comillas.

## Citas de Normas
Con identificación completa de la norma.

## Citas de Jurisprudencia
Con identificación del tribunal y criterio.

---

# Formato de Salida

## Ruta de Salida

Las bibliografías por unidad se generan en:
`outputs/bibliography/unidad_[numero]_biblio_v[version].md`

La bibliografía general se genera en:
`outputs/bibliography/bibliografia_general_v[version].md`

## Estructura de la Bibliografía

```markdown
# BIBLIOGRAFÍA

## Legislación

[Lista de normas citadas en orden alfabético]

## Jurisprudencia

[Lista de criterios citados en orden cronológico]

## Doctrina

[Lista de obras citadas en orden alfabético]

## Tratados Internacionales

[Lista de instrumentos citados]

## Fuentes Electrónicas

[Lista de recursos digitales citados]
```

---

# Uso con Otros Skills

Puede combinarse con:
- bibliography.md (para gestión bibliográfica).
- legal_research.md (para localizar fuentes).
- jurisprudence.md (para criterios judiciales).
- doctrine.md (para obras doctrinales).
- quality_control.md (para verificación).

---

# Uso por Agentes

Principalmente utilizado por:
- Citation Editor (ejecutor principal).
- Legal Writer (para insertar citas).
- Legal Reviewer (para validar fuentes).
- Quality Auditor (para verificar integridad).
- Publishing Editor (para consolidar bibliografía).

---

# Aplicación de Policies

Debe cumplir:
- CITATION_POLICY.md (reglas de citación).
- STYLE_GUIDE.md (formato editorial).
- WRITING_RULES.md (integración con contenido).
- GLOSSARY_RULES.md (terminología).
- OUTPUT_FORMAT_POLICY.md (formato de salida).

---

# Restricciones

Este Skill no permite:
- Inventar citas.
- Crear referencias inexistentes.
- Omitir datos bibliográficos.
- Mezclar formatos de citación.
- Utilizar fuentes no verificadas.
- Presentar proyectos como normas vigentes.

---

# Criterios de Calidad

Una gestión de citas debe cumplir:
- Toda cita tiene su referencia en bibliografía.
- Toda referencia en bibliografía está citada en el texto.
- El formato es uniforme en toda la obra.
- Las fuentes son verificables y vigentes.
- No existen duplicidades.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Memoria

Al finalizar cada gestión de citas, debes:
1. Actualizar `PROJECT_STATE.md` con las fuentes verificadas.
2. Registrar decisiones sobre formato de citación.
3. Documentar inconsistencias resueltas.

---

# Resultado Esperado

El Citation Skill garantiza que el libro de Derecho Económico Mexicano mantenga un sistema de citación sólido, uniforme y verificable, asegurando que toda afirmación relevante esté debidamente sustentada mediante fuentes auténticas y correctamente referenciadas, fortaleciendo la integridad académica de la obra.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial creada. |