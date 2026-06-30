# README.md

# Proyecto Derecho Económico
## Sistema Multiagente para la Elaboración de un Libro Universitario sobre Derecho Económico Mexicano

---

# Descripción

Este proyecto implementa un sistema multiagente especializado para diseñar, investigar, redactar, revisar y publicar un libro universitario de **Derecho Económico Mexicano**, dirigido principalmente a estudiantes de licenciatura en Derecho, sin perder el rigor técnico requerido por docentes, investigadores y profesionistas.

El sistema está diseñado para producir una obra académica con calidad editorial, fundamentación jurídica sólida y un enfoque pedagógico moderno, incorporando las reformas más recientes del marco jurídico mexicano, el Derecho Internacional, el Sistema Interamericano de Derechos Humanos, el Derecho de la Unión Europea, la doctrina contemporánea y la jurisprudencia nacional e internacional aplicable.

---

# Objetivo General

Desarrollar un libro completo de Derecho Económico que:

- Sea utilizado como texto universitario de referencia.
- Explique los temas con lenguaje claro, preciso y pedagógico.
- Mantenga rigor jurídico, científico y doctrinal.
- Integre legislación mexicana e internacional vigente.
- Incorpore jurisprudencia relevante y verificable.
- Utilice doctrina nacional e internacional actualizada.
- Incluya ejemplos, casos prácticos y preguntas de reflexión.
- Sea susceptible de actualización normativa permanente.

---

# Objetivos Específicos

- Diseñar y mantener una arquitectura multiagente modular y escalable.
- Separar estrictamente las responsabilidades entre agentes, habilidades (skills) y políticas (policies).
- Garantizar consistencia metodológica, editorial y terminológica en toda la obra.
- Automatizar procesos de investigación, redacción y control de calidad jurídica.
- Estandarizar la redacción académica bajo normas APA 7.
- Mantener un glosario jurídico unificado y dinámico.
- Facilitar futuras actualizaciones normativas mediante un sistema de versiones.

---

# Alcance

El proyecto comprende la elaboración integral de un libro universitario de Derecho Económico que incluirá:

- Desarrollo completo de todas las unidades del programa académico.
- Introducciones y objetivos de aprendizaje por unidad.
- Competencias específicas y transversales.
- Desarrollo temático con fundamentación doctrinal.
- Ejemplos contextualizados a la realidad mexicana.
- Casos prácticos basados en el método de caso.
- Conclusiones por unidad.
- Seis preguntas de reflexión por unidad.
- Bibliografía completa en formato APA 7.
- Glosario general de términos jurídicos y económicos.

---

# Público Objetivo

La obra está dirigida a:

- Estudiantes de Licenciatura en Derecho.
- Docentes universitarios e investigadores.
- Servidores públicos (COFECE, IFT, SHCP, etc.).
- Litigantes y consultores en materia económica.
- Profesionistas interesados en la intersección entre Derecho y Economía.

---

# Principios del Proyecto

- Rigor jurídico y tolerancia cero a alucinaciones.
- Calidad académica y científica.
- Claridad pedagógica y didáctica.
- Actualización normativa permanente.
- Neutralidad doctrinal y objetividad.
- Precisión terminológica.
- Coherencia metodológica.
- Consistencia editorial.
- Trazabilidad y verificabilidad de fuentes.

---

# Arquitectura General

El proyecto se organiza en los siguientes componentes raíz y directorios:

Proyecto-Derecho-Economico/
│
├── 01. README.md
├── 02. AGENTS.md
├── 03. ARCHITECTURE.md
│
├── agents/
├── skills/
├── policies/
├── templates/
└── outputs/

Cada componente tiene una función específica y no deberá mezclarse con los demás.

---

# Componentes del Sistema

## agents/
Contiene los prompts y definiciones de los agentes especializados responsables de coordinar, redactar, revisar y validar el contenido. Los agentes toman decisiones.

## skills/
Contiene habilidades reutilizables (conocimiento especializado) que son invocadas por los agentes para ejecutar tareas específicas. Los skills no toman decisiones.

## policies/
Contiene las reglas obligatorias (gobernanza) que gobiernan todo el proyecto. Ningún agente o skill puede ignorar una policy.

## templates/
Contiene las plantillas oficiales utilizadas durante la elaboración del libro para garantizar uniformidad en la estructura de los entregables.

## outputs/
Almacena los resultados generados por el sistema, incluyendo el manuscrito, glosario, bibliografía y el archivo de estado del proyecto (PROJECT_STATE.md).

---

# Flujo de Trabajo Multiagente

El sistema opera en tres fases estrictas con bucles de retroalimentación:

**Fase 1: Planificación (Requiere Aprobación Humana)**
1. curriculum_designer (Diseña índice)
2. pedagogy_specialist (Valida enfoque didáctico)
3. chief_editor (Aprueba estructura)

**Fase 2: Producción Iterativa (Por cada unidad/capítulo)**
4. legal_writer (Redacta borrador)
5. legal_reviewer (Revisa fundamento jurídico. Si falla, regresa al paso 4)
6. style_editor (Unifica tono y estilo)
7. citation_editor + glossary_editor (Formatean citas y términos)
8. quality_auditor (Audita calidad. Si falla, regresa al paso correspondiente)

**Fase 3: Publicación**
9. publishing_editor (Ensambla y exporta versión final)

---

# Intervención Humana (Human-in-the-Loop)

Dado el rigor requerido en materia jurídica, el sistema requiere validación humana en los siguientes puntos críticos:

- Aprobación del índice global y objetivos de aprendizaje.
- Validación de casos prácticos complejos o controversias jurídicas.
- Aprobación final de cada capítulo antes de su ensamblaje.
- Resolución de conflictos entre el legal_writer y el legal_reviewer.

---

# Características del Libro

El libro deberá:

- Basarse exclusivamente en legislación vigente y fuentes oficiales.
- Incorporar las reformas constitucionales y legales más recientes.
- Utilizar lenguaje universitario accesible pero técnicamente preciso.
- Mantener un enfoque didáctico basado en el método de caso.
- Explicar conceptos complejos de forma sencilla y estructurada.
- Incluir ejemplos contextualizados a la realidad económica de México.
- Relacionar teoría jurídica y práctica forense/consultiva.
- Integrar Derecho Comparado (EE.UU., Unión Europea) cuando sea pertinente.
- Incorporar el Sistema Interamericano de Derechos Humanos.
- Utilizar únicamente fuentes verificables y citadas bajo normas APA 7.

---

# Estándares de Calidad

Todo contenido generado deberá cumplir con:

- Exactitud jurídica verificable.
- Claridad pedagógica y didáctica.
- Consistencia editorial en toda la obra.
- Terminología uniforme y precisa.
- Actualización normativa vigente.
- Fundamentación doctrinal sólida.
- Soporte jurisprudencial relevante.
- Bibliografía verificable y en formato APA 7.

---

# Convenciones del Proyecto

- Los nombres de archivos serán permanentes y en minúsculas con guiones bajos.
- La estructura del proyecto no se modificará una vez aprobada.
- Cada archivo tendrá una única responsabilidad (Single Responsibility Principle).
- No se duplicarán funciones entre agentes y skills.
- Toda información jurídica deberá provenir de fuentes oficiales (DOF, SCJN, tratados internacionales) o académicas de prestigio.
- Los entregables en texto se generarán estrictamente en formato Markdown.

---

# Estado del Proyecto

| Componente | Estado | Descripción |
|------------|--------|-------------|
| 01. README.md | ✅ | Documentación principal completada. |
| 02. AGENTS.md | ✅ | Definición de agentes y flujos completada. |
| 03. ARCHITECTURE.md | ✅ | Arquitectura del sistema definida. |
| agents/ | ⏳ | Pendiente de desarrollo de prompts individuales. |
| skills/ | ⏳ | Pendiente de carga de bases de conocimiento. |
| policies/ | ⏳ | Pendiente de redacción de reglas de negocio. |
| templates/ |  | Pendiente de diseño de plantillas. |
| outputs/ | ⏳ | Se generará durante la fase de producción. |

---

# Licencia de Uso

Este proyecto constituye una arquitectura académica para la elaboración de obras universitarias mediante un sistema multiagente especializado. Su estructura está diseñada para facilitar el mantenimiento, la escalabilidad y la actualización continua del contenido jurídico y pedagógico.