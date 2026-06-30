# ARCHIVO 1: skills/jurisprudence.md (CREADO)

# Jurisprudence Skill
## Conocimiento Jurisprudencial Nacional e Internacional

---

# Propósito

Este Skill proporciona la base de conocimiento jurisprudencial especializado para el análisis e integración de criterios judiciales relevantes dentro del libro de Derecho Económico Mexicano.

Su finalidad es permitir que los agentes accedan a un repositorio estructurado de jurisprudencia verificable, organizada por materia, tribunal y tema, facilitando la identificación rápida de criterios aplicables.

**Diferenciación Clave:**
- `skills/jurisprudence.md` = Base de conocimiento jurisprudencial (QUÉ jurisprudencia existe).
- `skills/jurisprudence_analysis.md` = Metodología para analizar jurisprudencia (CÓMO analizarla).
- `policies/JURISPRUDENCE_POLICY.md` = Reglas para usar jurisprudencia (CUÁNDO y CÓMO citarla).

---

# Objetivo General

Proporcionar un catálogo estructurado de jurisprudencia verificable relacionada con el Derecho Económico Mexicano, organizado por:
- Tribunal emisor.
- Materia jurídica.
- Tema específico.
- Vigencia.
- Relevancia para el Derecho Económico.

---

# Capacidades Principales

## 1. Catálogo de Jurisprudencia de la Suprema Corte de Justicia de la Nación

Organiza criterios relacionados con:

### Constitución Económica
- Artículo 25: Rectoría económica del Estado.
- Artículo 26: Planeación democrática.
- Artículo 27: Propiedad y función social.
- Artículo 28: Competencia económica y monopolios.

### Competencia Económica
- Libre concurrencia.
- Prácticas monopólicas.
- Concentraciones empresariales.
- Facultades de la COFECE.

### Derechos Económicos
- Libertad de comercio.
- Libertad de trabajo.
- Propiedad privada.
- Seguridad jurídica.

### Regulación Económica
- Intervención estatal.
- Sectores estratégicos.
- Empresas productivas del Estado.
- Regulación de mercados.

## 2. Catálogo de Jurisprudencia de Tribunales Colegiados

Organiza criterios sobre:
- Amparo en materia económica.
- Conflictos regulatorios.
- Derecho mercantil.
- Derecho administrativo económico.

## 3. Catálogo de Jurisprudencia Internacional

### Sistema Interamericano
- Corte Interamericana de Derechos Humanos.
- Derechos económicos, sociales y culturales.
- Propiedad y expropiación.
- Debido proceso en materia económica.

### Sistema Europeo
- Tribunal de Justicia de la Unión Europea.
- Libre circulación de capitales.
- Competencia económica europea.
- Regulación del mercado interno.

## 4. Clasificación por Vigencia

Cada criterio debe clasificarse como:
- **Vigente:** Aplicable actualmente.
- **Derogado:** No aplicable, pero con valor histórico.
- **Contradicho:** Existencia de criterios opuestos.
- **En revisión:** Pendiente de resolución definitiva.

---

# Estructura del Catálogo Jurisprudencial

Cada entrada debe contener:

```markdown
## Identificación del Criterio

**Tribunal:** [Nombre del tribunal]
**Tipo:** [Tesis/Aislada/Jurisprudencia/Contradicción]
**Número de Registro:** [Número oficial]
**Fecha:** [Fecha de publicación]
**Materia:** [Constitucional/Mercantil/Administrativa]
**Tema:** [Tema específico]

## Problema Jurídico

[Descripción del problema que resuelve el criterio]

## Criterio Establecido

[Regla jurídica establecida por el tribunal]

## Aplicación al Derecho Económico

[Relación con el Derecho Económico Mexicano]

## Vigencia

[Estado actual del criterio]

## Fuente Oficial

[Referencia al Semanario Judicial de la Federación u otra fuente oficial]
```

---

# Áreas de Aplicación

Este Skill se utilizará para:

1. **Fundamentación Constitucional**
   - Identificar criterios sobre artículos 25, 26, 27 y 28.
   - Localizar precedentes sobre rectoría económica.

2. **Competencia Económica**
   - Encontrar criterios sobre prácticas monopólicas.
   - Identificar precedentes sobre concentraciones.

3. **Regulación de Mercados**
   - Localizar criterios sobre intervención estatal.
   - Identificar precedentes sobre sectores estratégicos.

4. **Derechos Económicos**
   - Encontrar criterios sobre libertad de comercio.
   - Identificar precedentes sobre propiedad privada.

5. **Derecho Internacional Económico**
   - Localizar criterios de tribunales internacionales.
   - Identificar estándares de protección de inversiones.

---

# Formato de Salida

## Ruta de Salida

Los catálogos jurisprudenciales se generan en:
`outputs/jurisprudence/catalogo_[materia]_v[version].md`

## Estructura del Catálogo

```markdown
# CATÁLOGO JURISPRUDENCIAL
## Materia: [descripción]
## Fecha: [fecha]
## Actualización: [última actualización]

### Sección 1: [Tema específico]

#### Criterio 1.1
**Tribunal:** [nombre]
**Registro:** [número]
**Fecha:** [fecha]
**Problema:** [descripción]
**Criterio:** [regla jurídica]
**Aplicación:** [relación con Derecho Económico]
**Vigencia:** [vigente/derogado/contradicho]
**Fuente:** [referencia oficial]

#### Criterio 1.2
[Estructura similar]
```

---

# Uso con Otros Skills

Puede combinarse con:
- jurisprudence_analysis.md (para análisis profundo).
- constitutional_interpretation.md (para interpretación constitucional).
- mexican_law.md (para integración con legislación).
- international_law.md (para criterios internacionales).
- legal_research.md (para investigación complementaria).

---

# Uso por Agentes

Principalmente utilizado por:
- Legal Writer (para fundamentar contenido).
- Legal Reviewer (para validar criterios citados).
- Citation Editor (para verificar referencias).
- Quality Auditor (para comprobar existencia).
- Curriculum Designer (para identificar temas relevantes).

---

# Aplicación de Policies

Debe cumplir:
- JURISPRUDENCE_POLICY.md (reglas de uso).
- CITATION_POLICY.md (formato de citas).
- MEXICAN_LEGAL_FRAMEWORK.md (marco nacional).
- INTERNATIONAL_FRAMEWORK.md (marco internacional).
- OUTPUT_FORMAT_POLICY.md (formato de salida).

---

# Restricciones

Este Skill no permite:
- Inventar criterios jurisprudenciales.
- Citar tesis inexistentes.
- Presentar criterios derogados como vigentes.
- Omitir la fuente oficial.
- Alterar el texto del criterio judicial.
- Presentar opiniones como jurisprudencia.

---

# Criterios de Calidad

Un catálogo jurisprudencial debe cumplir:
- Todos los criterios son verificables en fuentes oficiales.
- La clasificación por vigencia es correcta.
- La relación con el Derecho Económico está explicada.
- Las fuentes oficiales están correctamente citadas.
- El formato es uniforme y estructurado.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Memoria

Al finalizar cada catálogo, debes:
1. Actualizar `PROJECT_STATE.md` con los criterios identificados.
2. Registrar la fecha de última actualización del catálogo.
3. Documentar criterios nuevos incorporados.

---

# Resultado Esperado

El Jurisprudence Skill proporciona a los agentes del sistema una base de conocimiento jurisprudencial sólida, organizada y verificable, permitiendo que el libro de Derecho Económico Mexicano incorpore criterios judiciales reales y relevantes, fortaleciendo la formación del estudiante mediante el estudio de la interpretación judicial del Derecho Económico.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial creada. |

---

