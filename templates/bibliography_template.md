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