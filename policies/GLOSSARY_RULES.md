# ARCHIVO 4: policies/GLOSSARY_RULES.md (CORREGIDO)

# Reglas de Elaboración del Glosario
## Gestión de Terminología Jurídica Especializada

---

# Propósito

Establecer las reglas obligatorias para la creación, organización y actualización del glosario jurídico del libro de Derecho Económico Mexicano.

El glosario deberá funcionar como una herramienta académica de consulta que facilite al estudiante la comprensión de conceptos jurídicos, económicos y regulatorios especializados.

Esta política se enfoca EXCLUSIVAMENTE en las reglas para crear entradas del glosario (QUÉ debe contener cada término). NO define la metodología de gestión del glosario (eso corresponde a skills/glossary.md), ni el ejecutor (eso corresponde a agents/glossary_editor.md).

---

# Objetivo

Garantizar que los términos incorporados al glosario sean:
- Jurídicamente correctos.
- Académicamente útiles.
- Claros para estudiantes universitarios.
- Relacionados con el contenido desarrollado.
- Uniformes en toda la obra.

---

# Criterios de Selección de Términos

Los términos deberán incorporarse cuando sean:
- Conceptos fundamentales del Derecho Económico.
- Instituciones jurídicas relevantes.
- Categorías constitucionales.
- Conceptos económicos utilizados jurídicamente.
- Conceptos internacionales aplicables.
- Términos tecnológicos relacionados con regulación económica.
- Siglas y abreviaturas utilizadas en el libro.

---

# Estructura Obligatoria de Cada Entrada

Cada término deberá contener:

## Término
Nombre principal del concepto.

## Definición
Explicación clara, precisa y jurídicamente fundamentada del concepto.

Debe incluir:
- Significado jurídico.
- Características principales.
- Alcance del concepto.

## Fundamento Jurídico
Cuando corresponda deberá incluir:
- Constitución Política de los Estados Unidos Mexicanos.
- Leyes aplicables.
- Reglamentos.
- Tratados internacionales.
- Jurisprudencia relacionada.

## Contexto en Derecho Económico
Explicar:
- Relación del concepto con el Derecho Económico.
- Importancia dentro del sistema jurídico mexicano.
- Aplicación económica o regulatoria.

## Elementos Principales
Describir:
- Características.
- Componentes.
- Clasificaciones.
- Requisitos jurídicos.

## Ejemplo de Aplicación
Incluir cuando sea necesario:
- Caso práctico.
- Situación empresarial.
- Problema regulatorio.
- Aplicación institucional.

## Relación con Otros Conceptos
Indicar vínculos con:
- Instituciones jurídicas.
- Principios constitucionales.
- Conceptos económicos.
- Normas relacionadas.

## Fuentes
Registrar:
- Legislación.
- Jurisprudencia.
- Doctrina.
- Fuentes internacionales.

---

# Formato del Glosario

Los términos deberán organizarse alfabéticamente.

**Ejemplo:**

```markdown
## Competencia Económica

**Definición:**
[Explicación clara y precisa]

**Fundamento Jurídico:**
- Constitución: Art. 28 de la CPEUM.
- Leyes: Ley Federal de Competencia Económica.
- Instituciones: COFECE.

**Contexto en Derecho Económico:**
[Explicación de la relación]

**Elementos Principales:**
[Características y componentes]

**Ejemplo de Aplicación:**
[Caso o situación práctica]

**Relación con Otros Conceptos:**
[Vínculos con otros términos]

**Fuentes:**
[Referencias bibliográficas]
```

---

# Reglas de Redacción

Las definiciones deberán:
- Utilizar lenguaje académico claro.
- Evitar explicaciones excesivamente complejas.
- Mantener precisión jurídica.
- Evitar opiniones personales.
- Explicar el concepto dentro del contexto mexicano.
- Ser comprensibles para estudiantes universitarios.
- Incluir fundamento normativo cuando exista.

---

# Fuentes del Glosario

Los conceptos deberán basarse en:
- Legislación vigente.
- Doctrina jurídica reconocida.
- Jurisprudencia verificable.
- Organismos internacionales.
- Literatura académica especializada.

---

# Integración por Unidad

Cada unidad del libro deberá generar términos relevantes para integrarlos posteriormente al glosario general.

Los términos deberán guardar relación directa con:
- Los temas desarrollados.
- El marco jurídico analizado.
- Los conceptos utilizados.
- Las instituciones mencionadas.

---

# Actualización del Glosario

El glosario deberá actualizarse cuando existan:
- Reformas legislativas.
- Cambios jurisprudenciales.
- Nuevos conceptos tecnológicos.
- Nuevas tendencias internacionales.
- Términos nuevos incorporados en unidades posteriores.

---

# Reglas de Consistencia Terminológica

Una vez aprobado un término:
- Mantener la misma denominación en toda la obra.
- Evitar sinónimos innecesarios.
- Usar la misma definición base.
- Actualizar únicamente mediante revisión formal.
- Registrar en PROJECT_STATE.md las decisiones terminológicas.

---

# Prohibiciones

No se permite:
- Crear definiciones sin fundamento.
- Utilizar conceptos incorrectos.
- Copiar definiciones sin análisis.
- Incluir términos irrelevantes.
- Mantener conceptos jurídicos obsoletos sin actualización.
- Alterar términos aprobados sin justificación.
- Duplicar definiciones.

---

# Control de Calidad

Cada término deberá cumplir:
- [ ] Definición correcta y precisa.
- [ ] Relación con Derecho Económico explicada.
- [ ] Fuente verificable.
- [ ] Lenguaje comprensible para estudiantes.
- [ ] Utilidad académica.
- [ ] Actualización jurídica.
- [ ] Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Formato de Salida

## Ruta de Salida

Los glosarios parciales por unidad se generan en:
`outputs/glossary/unidad_[numero]_glossary_v[version].md`

El glosario general consolidado se genera en:
`outputs/glossary/glosario_general_v[version].md`

Todo contenido debe cumplir con OUTPUT_FORMAT_POLICY.md.

---

# Coordinación con Otros Componentes

Esta política debe coordinarse con:
- `skills/glossary.md`: Metodología de gestión del glosario.
- `agents/glossary_editor.md`: Ejecutor de la gestión.
- `policies/STYLE_GUIDE.md`: Uniformidad terminológica.
- `policies/OUTPUT_FORMAT_POLICY.md`: Formato de salida.

---

# Registro de Cambios

| Versión | Fecha | Responsable | Descripción del cambio |
|---------|-------|-------------|----------------------|
| v1.0 | 2026-07-01 | chief_editor | Versión inicial aprobada. |
| v1.1 | 2026-07-01 | chief_editor | Redefinición de fronteras vs skills/glossary.md. Agregadas secciones de formato de salida, OUTPUT_FORMAT_POLICY y coordinación con otros componentes. |

---