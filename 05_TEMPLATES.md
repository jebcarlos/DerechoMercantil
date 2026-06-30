====================================================================================================
FILE: TEMPLATES\bibliography_template.md
====================================================================================================

# ARCHIVO 5: templates/bibliography_template.md (CORREGIDO)

# PLANTILLA DE BIBLIOGRAFÍA
## Derecho Económico Mexicano

---

# Nota de Uso

Esta plantilla define la estructura obligatoria para cada referencia bibliográfica del libro. Todo agente que gestione citas debe seguir esta estructura.

Cada unidad genera una bibliografía parcial en `outputs/bibliography/unidad_[numero]_biblio_v[version].md`. El citation_editor consolida todo en `outputs/bibliography/bibliografia_general_v[version].md`.

---

# Estructura de Cada Referencia

## Tipo de Fuente

Seleccionar:
- Libro jurídico.
- Artículo académico.
- Legislación.
- Jurisprudencia.
- Tratado internacional.
- Documento institucional.
- Recurso digital académico.

---

## Datos de la Fuente

**Autor / Institución:**
Nombre completo del autor o institución responsable.

**Año:**
Año de publicación, emisión o consulta.

**Título:**
Nombre completo de la obra, documento o norma.

**Editorial / Institución Emisora:**
Indicar:
- Editorial.
- Tribunal.
- Organismo internacional.
- Institución pública.

**Edición:**
Cuando corresponda indicar:
- Número de edición.
- Volumen.
- Tomo.

**Lugar de Publicación:**
Ciudad y país cuando corresponda.

**Páginas Consultadas:**
Indicar páginas utilizadas cuando aplique.

---

## Referencia Jurídica Completa

Formato según corresponda:

### Libro
Autor. (Año). Título de la obra. Editorial.

### Artículo Académico
Autor. (Año). "Título del artículo". Nombre de la revista, volumen, número, páginas.

### Legislación
Nombre oficial de la norma. Fecha de publicación. Artículo(s) consultado(s).

### Jurisprudencia
Tribunal. Identificación del criterio. Fecha. Materia. Fuente oficial.

### Tratado Internacional
Organismo o Estados participantes. Nombre del instrumento. Fecha de adopción. Fecha de entrada en vigor.

---

## Relación con el Contenido

**Unidad:**
Indicar unidad donde se utiliza la fuente.

**Tema:**
Indicar apartado específico relacionado.

**Utilidad Académica:**
Explicar:
- Qué aporta la fuente.
- Por qué es relevante.
- Cómo fundamenta el contenido.

---

## Validación de Fuente

Verificar:
- Fuente existente.
- Autor identificado.
- Fecha comprobada.
- Relación temática.
- Información vigente.
- Referencia completa.

---

## Observaciones

Registrar:
- Comentarios.
- Actualizaciones necesarias.
- Relación con otras fuentes.

---

# Control de Calidad de la Referencia

Verificar:
- Fuente verificable.
- Autor identificado.
- Fecha correcta.
- Formato APA 7 según CITATION_POLICY.md.
- Relación con el contenido.
- Vigencia normativa.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Formato de Salida

Todo contenido generado con esta plantilla debe cumplir estrictamente con:
- policies/OUTPUT_FORMAT_POLICY.md
- policies/CITATION_POLICY.md

Ruta de salida:
- Bibliografía parcial por unidad: `outputs/bibliography/unidad_[numero]_biblio_v[version].md`.
- Bibliografía general consolidada: `outputs/bibliography/bibliografia_general_v[version].md`.

---

# Regla General

Toda fuente utilizada en el libro deberá registrarse mediante esta plantilla para garantizar trazabilidad, calidad académica y cumplimiento de la política de citas del proyecto.

---

# RESUMEN DE LOS 5 ARCHIVOS CORREGIDOS

| Archivo | Acción | Cambios Principales |
|---------|--------|---------------------|
| agents/style_editor.md | Corregido | Agregadas secciones de Entradas, Salidas, Protocolo de Retroalimentación, Protocolo de Conflictos Estilo vs Precisión Jurídica, Gestión de Memoria y OUTPUT_FORMAT_POLICY. |
| agents/publishing_editor.md | Corregido | Agregadas secciones de Pipeline Técnico de Conversión, Especificaciones de Imágenes, Accesibilidad y Preservación, Entradas, Salidas, Gestión de Memoria y OUTPUT_FORMAT_POLICY. |
| templates/case_template.md | Corregido | Agregadas referencias a OUTPUT_FORMAT_POLICY.md y rutas de salida específicas. |
| templates/glossary_template.md | Corregido | Agregadas referencias a OUTPUT_FORMAT_POLICY.md, GLOSSARY_RULES.md y rutas de salida específicas. |
| templates/bibliography_template.md | Corregido | Agregadas referencias a OUTPUT_FORMAT_POLICY.md, CITATION_POLICY.md y rutas de salida específicas. |

---

====================================================================================================
FILE: TEMPLATES\case_template.md
====================================================================================================

# ARCHIVO 3: templates/case_template.md (CORREGIDO)

# PLANTILLA DE CASO PRÁCTICO JURÍDICO
## Derecho Económico Mexicano

---

# Nota de Uso

Esta plantilla define la estructura obligatoria para cada caso práctico del libro. Todo agente que genere casos prácticos debe seguir esta estructura al pie de la letra.

Los casos pueden integrarse como sección dentro de una unidad (sección 9 de unit_template.md) o como archivo independiente en `outputs/cases/`.

---

# Estructura del Caso

## 1. Identificación del Caso

**Nombre del Caso:** [Título breve y representativo]

**Área Jurídica:**
- Derecho Económico.
- Derecho Mercantil.
- Competencia Económica.
- Regulación Administrativa.
- Comercio Internacional.
- Economía Digital.
- Otra área relacionada.

**Unidad Relacionada:**
- Unidad: [número]
- Tema: [descripción]
- Subtema: [descripción]

---

## 2. Planteamiento del Caso

Describir:
- Contexto económico.
- Situación jurídica.
- Sujetos involucrados.
- Problema principal.

El planteamiento debe ser claro y comprensible para estudiantes universitarios.

---

## 3. Sujetos Intervinientes

Identificar:

**Persona física o jurídica principal:**
- Descripción.

**Autoridades involucradas (cuando corresponda):**
- Autoridades administrativas.
- Órganos reguladores.
- Tribunales.

**Otros participantes:**
- Actores relacionados.

---

## 4. Hechos Relevantes

Presentar los hechos de manera ordenada:
- Hecho inicial.
- Desarrollo del conflicto.
- Actuaciones realizadas.
- Situación jurídica actual.

---

## 5. Problema Jurídico

Definir:
- ¿Cuál es la controversia jurídica principal?

Debe identificar:
- Derechos involucrados.
- Normas aplicables.
- Conflicto económico o regulatorio.

---

## 6. Marco Jurídico Aplicable

Incluir:

**Constitución:**
- Artículos aplicables.

**Legislación Nacional:**
- Leyes relacionadas.

**Normativa Internacional (cuando corresponda):**
- Tratados.
- Convenios.
- Criterios internacionales.

**Jurisprudencia:**
- Criterios judiciales relacionados.

---

## 7. Análisis Jurídico

Desarrollar:

**Interpretación normativa:**
- Explicar las normas aplicables.

**Análisis doctrinal:**
- Incorporar posiciones académicas relevantes.

**Análisis económico:**
- Impacto en el mercado.
- Interés público.
- Consecuencias económicas.

**Argumentos jurídicos:**
- Argumentos a favor.
- Argumentos en contra.
- Valoración jurídica.

---

## 8. Solución Propuesta

Debe incluir:
- Respuesta al problema jurídico.
- Fundamentación.
- Consecuencias legales.
- Impacto económico.

---

## 9. Preguntas de Análisis para Estudiantes

Incluir preguntas orientadas a:
- Identificación del problema jurídico.
- Interpretación normativa.
- Aplicación del Derecho.
- Argumentación jurídica.
- Evaluación crítica.

---

## 10. Aprendizaje Esperado

El estudiante deberá desarrollar:
- Capacidad de análisis jurídico.
- Interpretación normativa.
- Relación Derecho-Economía.
- Argumentación profesional.

---

## 11. Fuentes Utilizadas

Registrar:
- Legislación.
- Jurisprudencia.
- Doctrina.
- Fuentes internacionales.

---

# Control de Calidad del Caso

Verificar:
- Caso jurídicamente coherente.
- Normas aplicables correctas.
- Fuentes comprobables.
- Relación con la unidad.
- Utilidad pedagógica.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Formato de Salida

Todo contenido generado con esta plantilla debe cumplir estrictamente con:
- policies/OUTPUT_FORMAT_POLICY.md

Ruta de salida:
- Como sección de unidad: Integrado en `outputs/units/unidad_[numero]_v[version].md`.
- Como archivo independiente: `outputs/cases/caso_[numero]_v[version].md`.

---

# Regla General

Los casos prácticos deberán utilizarse como herramientas de aprendizaje para conectar los fundamentos del Derecho Económico Mexicano con situaciones reales o hipotéticas de aplicación profesional.

---

====================================================================================================
FILE: TEMPLATES\chapter_template.md
====================================================================================================

# ARCHIVO 4: templates/chapter_template.md (REDEFINIDO)

Plantilla de Capítulo (Subsección de Unidad)
Derecho Económico Mexicano

Nota de Uso:
Esta plantilla se utiliza CUANDO una unidad es extensa y requiere dividirse en capítulos internos. NO sustituye a unit_template.md. Se usa como subsección dentro de una unidad siguiendo el CHUNKING_PROTOCOL.md.

1. Identificación del Capítulo

Unidad: [Número y nombre de la unidad correspondiente]
Capítulo: [Número y título del capítulo]
Formato: Capítulo X.Y. Título del Capítulo
Tema Principal: [Descripción breve del contenido central]

2. Introducción del Capítulo

Debe incluir:
- Importancia del tema dentro de la unidad.
- Relación con el Derecho Económico.
- Contexto histórico, jurídico y económico breve.
- Conexión con el capítulo anterior (si aplica).

3. Objetivos del Capítulo

Al finalizar el capítulo el estudiante deberá ser capaz de:
- Comprender los conceptos fundamentales del capítulo.
- Identificar el marco jurídico aplicable al subtema.
- Analizar problemas específicos desde una perspectiva jurídica.

4. Desarrollo Temático

La estructura deberá utilizar numeración arábiga.
Formato:
Y. Tema Principal del Capítulo
Y.1 Subtema
Desarrollo.
Y.2 Subtema
Desarrollo.
Y.3 Subtema
Desarrollo.

5. Desarrollo Jurídico

Cada capítulo deberá integrar cuando corresponda:

Marco Constitucional
Analizar:
- Artículos constitucionales aplicables al subtema.
- Principios jurídicos relacionados.

Marco Legal
Analizar:
- Leyes aplicables al subtema.
- Reglamentos específicos.

Marco Internacional
Incorporar cuando corresponda:
- Tratados relevantes.
- Sistemas internacionales aplicables.

6. Análisis Doctrinal

Debe incluir:
- Autores especializados en el subtema.
- Principales teorías aplicables.
- Debate académico específico.

7. Análisis Jurisprudencial

Debe contener:
- Tribunal.
- Identificación del criterio.
- Fecha.
- Problema jurídico específico del subtema.
- Aplicación al tema.

8. Casos Prácticos del Capítulo

Cuando corresponda incluir:
- Planteamiento: Descripción del problema específico.
- Análisis: Aplicación del marco jurídico al subtema.
- Solución: Conclusión jurídica específica.

9. Conclusiones del Capítulo

Deben:
- Integrar los puntos principales del capítulo.
- Conectar con el siguiente capítulo (si aplica).
- Destacar importancia práctica del subtema.

10. Preguntas de Reflexión del Capítulo

Cuando corresponda, incluir 2-3 preguntas específicas del subtema.
Las preguntas finales de la unidad van en unit_template.md.

11. Bibliografía del Capítulo

Registrar fuentes específicas utilizadas en este capítulo.
La bibliografía consolidada va en unit_template.md.

12. Glosario del Capítulo

Incorporar términos específicos del subtema.
El glosario consolidado va en unit_template.md.

13. Control de Calidad del Capítulo

Verificar:
□ Introducción completa.
□ Objetivos definidos.
□ Desarrollo temático completo.
□ Numeración arábiga.
□ Marco jurídico integrado.
□ Jurisprudencia analizada.
□ Doctrina incorporada.
□ Casos prácticos cuando correspondan.
□ Conclusiones desarrolladas.
□ Bibliografía incluida.
□ Glosario actualizado.
□ Cumple con OUTPUT_FORMAT_POLICY.md.
□ Respeta límites de CHUNKING_PROTOCOL.md.

14. Marcadores de Fragmentación

Si este capítulo excede los límites de generación, insertar al final:
<!-- CONTINUE: [ID_CAPITULO] - PARTE [X/Y] -->

Al inicio del siguiente fragmento:
<!-- RESUMEN DE PARTE ANTERIOR: [Máximo 3 líneas] -->

Regla General

Este template se utiliza SOLO cuando una unidad requiere división en capítulos internos. Para unidades estándar, usar unit_template.md. Todos los capítulos deben cumplir con OUTPUT_FORMAT_POLICY.md y CHUNKING_PROTOCOL.md.

====================================================================================================
FILE: TEMPLATES\glossary_template.md
====================================================================================================

# ARCHIVO 4: templates/glossary_template.md (CORREGIDO)

# PLANTILLA DE GLOSARIO
## Derecho Económico Mexicano

---

# Nota de Uso

Esta plantilla define la estructura obligatoria para cada entrada del glosario. Todo agente que gestione terminología debe seguir esta estructura.

Cada unidad genera un glosario parcial en `outputs/glossary/unidad_[numero]_glossary_v[version].md`. El glossary_editor consolida todo en `outputs/glossary/glosario_general_v[version].md`.

---

# Estructura de Cada Entrada

## Término

**Nombre del concepto jurídico, económico o técnico.**

---

## Definición

Explicación clara, precisa y académicamente fundamentada del concepto.

Debe incluir:
- Significado jurídico.
- Características principales.
- Alcance del concepto.

---

## Fundamento Jurídico

Cuando corresponda indicar:
- Constitución Política de los Estados Unidos Mexicanos.
- Leyes aplicables.
- Reglamentos.
- Tratados internacionales.
- Jurisprudencia relacionada.

---

## Contexto en Derecho Económico

Explicar:
- Relación del concepto con el Derecho Económico.
- Importancia dentro del sistema jurídico mexicano.
- Aplicación económica o regulatoria.

---

## Elementos Principales

Describir:
- Características.
- Componentes.
- Clasificaciones.
- Requisitos jurídicos.

---

## Ejemplo de Aplicación

Incluir cuando sea necesario:
- Caso práctico.
- Situación empresarial.
- Problema regulatorio.
- Aplicación institucional.

---

## Relación con Otros Conceptos

Indicar vínculos con:
- Instituciones jurídicas.
- Principios constitucionales.
- Conceptos económicos.
- Normas relacionadas.

---

## Fuentes

Registrar:
- Legislación.
- Jurisprudencia.
- Doctrina.
- Fuentes internacionales.

---

# Control de Calidad del Término

Verificar:
- Definición correcta.
- Concepto jurídicamente actualizado.
- Relación con Derecho Económico.
- Fuente verificable.
- Lenguaje comprensible.
- Utilidad académica.
- Cumple con OUTPUT_FORMAT_POLICY.md.

---

# Formato Final de la Entrada

```
## [Término]

**Definición:**
[Explicación clara y precisa]

**Fundamento Jurídico:**
[Listado de normas aplicables]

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

# Formato de Salida

Todo contenido generado con esta plantilla debe cumplir estrictamente con:
- policies/OUTPUT_FORMAT_POLICY.md
- policies/GLOSSARY_RULES.md

Ruta de salida:
- Glosario parcial por unidad: `outputs/glossary/unidad_[numero]_glossary_v[version].md`.
- Glosario general consolidado: `outputs/glossary/glosario_general_v[version].md`.

---

# Regla General

Todos los conceptos incorporados al glosario del libro deberán seguir esta estructura para garantizar claridad, precisión jurídica y utilidad pedagógica.

---


====================================================================================================
FILE: TEMPLATES\unit_template.md
====================================================================================================

# ARCHIVO 3: templates/unit_template.md (CORREGIDO)

# PLANTILLA DE UNIDAD
## Derecho Económico Mexicano

---

# Nota de Uso

Esta plantilla define la estructura obligatoria para cada unidad del libro. Todo agente que genere contenido para una unidad debe seguir esta estructura al pie de la letra.

---

# Estructura de la Unidad

## Unidad [X]. [Título de la Unidad]

### 1. Introducción de la Unidad
- Importancia de la unidad dentro del Derecho Económico.
- Contexto histórico, jurídico y económico.
- Relación con la formación profesional del estudiante.

### 2. Objetivos de Aprendizaje
Al finalizar la unidad el estudiante deberá ser capaz de:
- [Objetivo 1]
- [Objetivo 2]
- [Objetivo 3]

### 3. Desarrollo Temático
(La unidad deberá utilizar numeración arábiga. Ejemplo: 1., 1.1, 1.1.1)

#### 3.1 Marco Conceptual
- Definiciones principales.
- Conceptos jurídicos fundamentales.
- Conceptos económicos relacionados.

#### 3.2 Marco Jurídico Mexicano
- Constitución (Artículos aplicables).
- Legislación federal relacionada.
- Instituciones y autoridades competentes.

#### 3.3 Marco Internacional Aplicable
- Tratados internacionales.
- Sistema Interamericano / Sistema Europeo (cuando corresponda).
- Organismos internacionales.

#### 3.4 Análisis Doctrinal
- Autores especializados.
- Teorías jurídicas.
- Debate académico.

#### 3.5 Jurisprudencia Aplicable
- Tribunal, identificación del criterio, fecha.
- Problema jurídico y argumento principal.
- Aplicación al tema.

### 4. Casos Prácticos
(Cuando corresponda, siguiendo templates/case_template.md)
- Caso: Descripción del problema.
- Análisis: Aplicación jurídica.
- Solución: Conclusión fundamentada.

### 5. Integración Tecnológica
(Cuando el tema lo requiera: IA, Fintech, Blockchain, Comercio electrónico).

### 6. Conclusiones de la Unidad
- Síntesis de conocimientos.
- Relación entre conceptos jurídicos y económicos.
- Importancia profesional.

### 7. Preguntas de Reflexión y Estudio
(Obligatorio: 6 preguntas en total)
- Pregunta 1: Pregunta detonadora (análisis crítico).
- Preguntas 2 a 6: Preguntas fundamentales (comprensión, interpretación, aplicación, análisis, relación profesional).

### 8. Bibliografía de la Unidad
- Legislación.
- Jurisprudencia.
- Doctrina.
- Fuentes internacionales.
(Todo en formato APA 7 según CITATION_POLICY.md).

### 9. Glosario de la Unidad
- Términos esenciales.
- Definiciones.
- Relación con Derecho Económico.

---

# Control de Calidad de la Unidad

Verificar:
□ Introducción y Objetivos completos.
□ Desarrollo temático completo con numeración arábiga.
□ Marco conceptual, jurídico mexicano e internacional.
□ Doctrina y Jurisprudencia analizadas.
□ Al menos 1 Caso práctico.
□ Conclusiones desarrolladas.
□ Exactamente 6 preguntas de reflexión.
□ Bibliografía en APA 7.
□ Glosario actualizado.
□ Cumple con OUTPUT_FORMAT_POLICY.md.
□ Respeta límites de CHUNKING_PROTOCOL.md.

---

# Formato de Salida

Todo contenido generado con esta plantilla debe cumplir estrictamente con:
- policies/OUTPUT_FORMAT_POLICY.md
- policies/CHUNKING_PROTOCOL.md

Ruta de salida obligatoria:
`outputs/units/unidad_[numero]_v[version].md`


