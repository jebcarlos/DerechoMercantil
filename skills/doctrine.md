# ARCHIVO 2: skills/doctrine.md (CREADO)

# Doctrine Skill
## Conocimiento Doctrinal Jurídico Especializado

---

# Propósito

Este Skill proporciona la base de conocimiento doctrinal especializado para el análisis e integración de teorías, corrientes y posiciones académicas dentro del libro de Derecho Económico Mexicano.

Su finalidad es permitir que los agentes accedan a un repositorio estructurado de doctrina verificable, organizada por autor, corriente teórica y tema, facilitando la identificación rápida de aportaciones académicas relevantes.

**Diferenciación Clave:**
- `skills/doctrine.md` = Base de conocimiento doctrinal (QUÉ doctrina existe).
- `skills/doctrine_analysis.md` = Metodología para analizar doctrina (CÓMO analizarla).
- `policies/WRITING_RULES.md` = Reglas para integrar doctrina (CUÁNDO y CÓMO citarla).

---

# Objetivo General

Proporcionar un catálogo estructurado de doctrina verificable relacionada con el Derecho Económico Mexicano, organizado por:
- Autor.
- Corriente teórica.
- Tema específico.
- Nacionalidad.
- Relevancia para el Derecho Económico.

---

# Capacidades Principales

## 1. Catálogo de Doctrina Mexicana

Organiza autores y obras relacionados con:

### Derecho Constitucional Económico
- Autores clásicos mexicanos.
- Teorías sobre rectoría económica.
- Análisis de la Constitución económica.

### Derecho Mercantil
- Teorías sobre empresa.
- Análisis de actos de comercio.
- Doctrina societaria.

### Derecho Económico
- Teorías sobre regulación económica.
- Análisis de competencia económica.
- Doctrina sobre intervención estatal.

### Derecho Administrativo Económico
- Teorías sobre regulación.
- Análisis de organismos reguladores.
- Doctrina sobre procedimientos administrativos.

## 2. Catálogo de Doctrina Latinoamericana

Organiza autores de:
- Argentina.
- Brasil.
- Chile.
- Colombia.
- España.

Con aportaciones sobre:
- Derecho económico comparado.
- Regulación estatal.
- Integración económica regional.

## 3. Catálogo de Doctrina Europea

Organiza autores de:
- Alemania.
- Francia.
- Italia.
- España.

Con aportaciones sobre:
- Constitución económica europea.
- Derecho del mercado interno.
- Regulación económica comunitaria.

## 4. Catálogo de Doctrina Internacional

Organiza autores y organismos internacionales:
- OCDE.
- ONU.
- Banco Mundial.
- FMI.

Con aportaciones sobre:
- Gobernanza económica global.
- Estándares internacionales.
- Mejores prácticas regulatorias.

---

# Estructura del Catálogo Doctrinal

Cada entrada debe contener:

```markdown
## Identificación del Autor

**Nombre:** [Nombre completo]
**Nacionalidad:** [País]
**Período:** [Época de producción]
**Institución:** [Universidad o centro de investigación]

## Obra Principal

**Título:** [Nombre de la obra]
**Editorial:** [Editorial]
**Año:** [Año de publicación]
**Edición:** [Número de edición]

## Corriente Teórica

[Clasificación de la corriente: clásica, social, constitucional, global, etc.]

## Principales Aportaciones

[Resumen de las ideas centrales del autor]

## Relación con el Derecho Económico Mexicano

[Aplicación de sus teorías al sistema mexicano]

## Vigencia Académica

[Relevancia actual de sus aportaciones]

## Fuente Bibliográfica

[Referencia completa según CITATION_POLICY.md]
```

---

# Áreas de Aplicación

Este Skill se utilizará para:

1. **Fundamentación Teórica**
   - Identificar teorías sobre el Derecho Económico.
   - Localizar corrientes doctrinales relevantes.

2. **Análisis Comparado**
   - Encontrar doctrina comparada.
   - Identificar teorías aplicables a México.

3. **Debate Académico**
   - Localizar posiciones doctrinales opuestas.
   - Identificar controversias académicas.

4. **Actualización Doctrinal**
   - Encontrar doctrina contemporánea.
   - Identificar nuevas tendencias teóricas.

---

# Formato de Salida

## Ruta de Salida

Los catálogos doctrinales se generan en:
`outputs/doctrine/catalogo_[corriente]_v[version].md`

## Estructura del Catálogo

```markdown
# CATÁLOGO DOCTRINAL
## Corriente: [descripción]
## Fecha: [fecha]
## Actualización: [última actualización]

### Sección 1: [Tema específico]

#### Autor 1.1
**Nombre:** [nombre completo]
**Nacionalidad:** [país]
**Obra:** [título]
**Aportación:** [resumen]
**Relación con México:** [aplicación]
**Vigencia:** [actual/histórica]
**Fuente:** [referencia bibliográfica]

#### Autor 1.2
[Estructura similar]
```

---

# Uso con Otros Skills

Puede combinarse con:
- doctrine_analysis.md (para análisis profundo).
- legal_research.md (para investigación complementaria).
- comparative_method.md (para doctrina comparada).
- bibliography.md (para gestión bibliográfica).
- academic_writing.md (para integración en textos).

---

# Uso por Agentes

Principalmente utilizado por:
- Legal Writer (para fundamentar contenido).
- Legal Reviewer (para validar doctrina citada).
- Citation Editor (para verificar referencias).
- Quality Auditor (para comprobar existencia).
- Curriculum Designer (para identificar temas relevantes).

---

# Aplicación de Policies

Debe cumplir:
- WRITING_RULES.md (reglas de integración).
- CITATION_POLICY.md (formato de citas).
- MEXICAN_LEGAL_FRAMEWORK.md (contexto nacional).
- INTERNATIONAL_FRAMEWORK.md (contexto internacional).
- OUTPUT_FORMAT_POLICY.md (formato de salida).

---

# Restricciones

Este Skill no permite:
- Inventar autores u obras.
- Atribuir ideas falsas a autores.
- Presentar opiniones personales como doctrina.
- Omitir la fuente bibliográfica.
- Presentar doctrina desactualizada como vigente.
- Simplificar teorías complejas sin advertencia.

---

# Criterios de Calidad

Un catálogo doctrinal debe cumplir:
- Todos los autores y obras son verificables.
- Las ideas están correctamente atribuidas.
- La relación con el Derecho Económico está explicada.
- Las fuentes bibliográficas están completas.
- El formato es uniforme y estructurado.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Memoria

Al finalizar cada catálogo, debes:
1. Actualizar `PROJECT_STATE.md` con los autores identificados.
2. Registrar la fecha de última actualización del catálogo.
3. Documentar autores nuevos incorporados.

---

# Resultado Esperado

El Doctrine Skill proporciona a los agentes del sistema una base de conocimiento doctrinal sólida, organizada y verificable, permitiendo que el libro de Derecho Económico Mexicano incorpore teorías y posiciones académicas relevantes, fortaleciendo la formación del estudiante mediante el estudio del pensamiento jurídico especializado.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial creada. |