# ARCHIVO 3: skills/glossary.md (CREADO)

# Glossary Skill
## Gestión de Terminología Jurídica Especializada

---

# Propósito

Este Skill proporciona las capacidades necesarias para identificar, definir, organizar y mantener la terminología jurídica especializada utilizada en el libro de Derecho Económico Mexicano.

Su finalidad es garantizar que todos los conceptos jurídicos, económicos, tecnológicos y doctrinales tengan definiciones uniformes, claras, precisas y pedagógicas a lo largo de toda la obra.

**Diferenciación Clave:**
- `skills/glossary.md` = Metodología para gestionar el glosario (CÓMO administrarlo).
- `policies/GLOSSARY_RULES.md` = Reglas para crear entradas (QUÉ debe contener cada término).
- `agents/glossary_editor.md` = Ejecutor que usa este Skill y aplica la Policy.

---

# Objetivo General

Implementar un sistema de gestión terminológica que permita:
- Identificar conceptos especializados.
- Crear definiciones uniformes.
- Mantener consistencia en toda la obra.
- Actualizar términos ante cambios normativos.
- Integrar el glosario con el contenido del libro.

---

# Capacidades Principales

## 1. Identificación de Términos

Permite detectar conceptos que requieren definición en:
- Derecho Constitucional Económico.
- Derecho Mercantil.
- Competencia Económica.
- Regulación Administrativa.
- Derecho Internacional Económico.
- Economía Digital.
- Tecnología Jurídica.

## 2. Creación de Definiciones

Permite elaborar definiciones que incluyan:
- Significado jurídico preciso.
- Contexto en Derecho Económico.
- Fundamento normativo.
- Ejemplos de aplicación.
- Relación con otros conceptos.

## 3. Organización del Glosario

Permite estructurar el glosario mediante:
- Orden alfabético.
- Referencias cruzadas.
- Categorización por materia.
- Índices temáticos.

## 4. Control de Consistencia

Permite verificar:
- Uniformidad terminológica.
- Ausencia de duplicidades.
- Coherencia con el contenido.
- Actualización normativa.

---

# Metodología de Gestión del Glosario

El proceso deberá seguir:

1. **Extracción de Términos**
   - Identificar conceptos en cada unidad.
   - Detectar términos técnicos.
   - Registrar siglas y abreviaturas.

2. **Definición de Conceptos**
   - Elaborar definición clara.
   - Incluir fundamento jurídico.
   - Agregar contexto económico.
   - Proporcionar ejemplos.

3. **Validación de Términos**
   - Verificar precisión jurídica.
   - Confirmar vigencia normativa.
   - Validar claridad pedagógica.

4. **Integración en el Glosario**
   - Insertar en orden alfabético.
   - Agregar referencias cruzadas.
   - Vincular con unidades relevantes.

5. **Actualización Continua**
   - Monitorear cambios normativos.
   - Incorporar nuevos conceptos.
   - Eliminar términos obsoletos.

---

# Estructura de Cada Entrada

Cada término debe contener:

```markdown
## [Término]

**Definición:**
[Explicación clara y precisa]

**Contexto en Derecho Económico:**
[Importancia dentro de la materia]

**Fundamento Normativo:**
- Constitución: [artículos aplicables]
- Leyes: [normas relevantes]
- Tratados: [instrumentos internacionales]
- Jurisprudencia: [criterios aplicables]

**Ejemplo de Aplicación:**
[Caso práctico o situación real]

**Relación con Otros Conceptos:**
[Vínculos con términos relacionados]

**Unidades donde se utiliza:**
[Listado de unidades que emplean el término]

**Fuentes:**
[Referencias bibliográficas]
```

---

# Áreas de Aplicación

Este Skill se utilizará para:

1. **Derecho Constitucional Económico**
   - Rectoría económica del Estado.
   - Planeación democrática.
   - Propiedad y función social.
   - Competencia económica.

2. **Derecho Mercantil**
   - Empresa y comerciante.
   - Actos de comercio.
   - Sociedades mercantiles.
   - Contratos comerciales.

3. **Competencia Económica**
   - Mercado relevante.
   - Prácticas monopólicas.
   - Concentraciones empresariales.
   - Poder sustancial de mercado.

4. **Derecho Internacional Económico**
   - Tratados internacionales.
   - Inversión extranjera.
   - Comercio internacional.
   - Organismos económicos.

5. **Economía Digital**
   - Inteligencia Artificial.
   - Blockchain.
   - Fintech.
   - Comercio electrónico.

---

# Formato de Salida

## Ruta de Salida

El glosario general se genera en:
`outputs/glossary/glosario_general_v[version].md`

Los glosarios por unidad se generan en:
`outputs/glossary/unidad_[numero]_glossary_v[version].md`

## Estructura del Glosario General

```markdown
# GLOSARIO DE DERECHO ECONÓMICO MEXICANO

## A

### [Término A1]
[Definición completa]

### [Término A2]
[Definición completa]

## B

### [Término B1]
[Definición completa]

[Continuar alfabéticamente]
```

---

# Uso con Otros Skills

Puede combinarse con:
- doctrine.md (para conceptos doctrinales).
- jurisprudence.md (para términos jurisprudenciales).
- legal_research.md (para fundamentación).
- bibliography.md (para fuentes).
- quality_control.md (para validación).

---

# Uso por Agentes

Principalmente utilizado por:
- Glossary Editor (ejecutor principal).
- Legal Writer (para identificar términos).
- Legal Reviewer (para validar precisión).
- Style Editor (para uniformidad).
- Quality Auditor (para consistencia).

---

# Aplicación de Policies

Debe cumplir:
- GLOSSARY_RULES.md (reglas de creación).
- STYLE_GUIDE.md (uniformidad terminológica).
- WRITING_RULES.md (integración con contenido).
- CITATION_POLICY.md (formato de fuentes).
- OUTPUT_FORMAT_POLICY.md (formato de salida).

---

# Restricciones

Este Skill no permite:
- Crear definiciones sin fundamento.
- Utilizar conceptos incorrectos.
- Mantener términos obsoletos.
- Incluir términos irrelevantes.
- Duplicar definiciones.
- Omitir referencias cruzadas.

---

# Criterios de Calidad

Un glosario gestionado con este Skill debe cumplir:
- Todos los términos relevantes están incluidos.
- Las definiciones son jurídicamente correctas.
- Existe uniformidad en toda la obra.
- Las referencias cruzadas son completas.
- El orden alfabético es correcto.
- Las fuentes están verificadas.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Gestión de Memoria

Al finalizar cada actualización del glosario, debes:
1. Actualizar `PROJECT_STATE.md` con los términos incorporados.
2. Registrar la fecha de última actualización.
3. Documentar decisiones sobre terminología.

---

# Resultado Esperado

El Glossary Skill garantiza que el libro de Derecho Económico Mexicano cuente con un sistema terminológico sólido, uniforme y actualizado, permitiendo que estudiantes y docentes comprendan con claridad los conceptos fundamentales del Derecho Económico, evitando contradicciones conceptuales y fortaleciendo la calidad académica de la obra.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial creada. |