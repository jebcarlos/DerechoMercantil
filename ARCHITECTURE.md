# ARCHITECTURE.md

# Arquitectura del Sistema Multiagente
## Proyecto Editorial para la Elaboración del Libro "Derecho Económico Mexicano"

---

# Propósito

Este documento define la arquitectura oficial del proyecto.

Su finalidad es establecer una estructura única, estable y escalable para el desarrollo, mantenimiento y actualización del libro.

Una vez aprobada esta arquitectura, no deberá modificarse durante el desarrollo del proyecto, salvo que exista una decisión expresa de rediseño integral.

---

# Principios Arquitectónicos

La arquitectura se basa en los siguientes principios:

- Responsabilidad única.
- Modularidad.
- Escalabilidad.
- Reutilización.
- Separación de responsabilidades.
- Bajo acoplamiento.
- Alta cohesión.
- Mantenibilidad.
- Trazabilidad.
- Consistencia.
- Tolerancia cero a alucinaciones jurídicas.

---

# Estructura General

Proyecto-Derecho-Economico/

01. README.md
02. AGENTS.md
03. ARCHITECTURE.md

agents/
skills/
policies/
templates/
outputs/

Cada directorio tiene una responsabilidad exclusiva.

---

# Organización del Proyecto

## agents/

Contiene los agentes especializados responsables de coordinar, analizar, redactar, revisar y aprobar los entregables del proyecto.

Los agentes toman decisiones.

---

## skills/

Contiene habilidades reutilizables utilizadas por los agentes para ejecutar tareas específicas.

Los skills no toman decisiones.

---

## policies/

Contiene las reglas obligatorias del proyecto.

Toda generación de contenido deberá cumplirlas.

---

## templates/

Contiene las plantillas oficiales para garantizar uniformidad documental.

---

## outputs/

Contiene los documentos generados por el sistema.

No deberá modificarse manualmente.

---

# Estructura Completa

Proyecto-Derecho-Economico/
│
├── 01. README.md
├── 02. AGENTS.md
├── 03. ARCHITECTURE.md
│
├── agents/
│   ├── chief_editor.md
│   ├── citation_editor.md
│   ├── curriculum_designer.md
│   ├── glossary_editor.md
│   ├── instructional_design_specialist.md
│   ├── legal_reviewer.md
│   ├── legal_writer.md
│   ├── pedagogy_specialist.md
│   ├── project_manager.md
│   ├── publishing_editor.md
│   ├── quality_auditor.md
│   └── style_editor.md
│
├── skills/
│   ├── academic_writing.md
│   ├── bibliography.md
│   ├── case_method.md
│   ├── citation.md
│   ├── comparative_law.md
│   ├── constitutional_interpretation.md
│   ├── constitutional_law.md
│   ├── doctrine.md
│   ├── doctrine_analysis.md
│   ├── glossary.md
│   ├── international_law.md
│   ├── jurisprudence.md
│   ├── jurisprudence_analysis.md
│   ├── legal_reasoning.md
│   ├── legal_research.md
│   ├── mexican_law.md
│   ├── quality_control.md
│   ├── teaching.md
│   ├── technology.md
│   └── update_monitor.md
│
├── policies/
│   ├── BOOK_STRUCTURE.md
│   ├── CHUNKING_PROTOCOL.md
│   ├── CITATION_POLICY.md
│   ├── GLOSSARY_RULES.md
│   ├── INTERNATIONAL_FRAMEWORK.md
│   ├── JURISPRUDENCE_POLICY.md
│   ├── MEXICAN_LEGAL_FRAMEWORK.md
│   ├── OUTPUT_FORMAT_POLICY.md
│   ├── PEDAGOGY.md
│   ├── QUALITY_CHECKLIST.md
│   ├── STYLE_GUIDE.md
│   └── WRITING_RULES.md
│
├── templates/
│   ├── bibliography_template.md
│   ├── case_template.md
│   ├── chapter_template.md
│   ├── glossary_template.md
│   └── unit_template.md
│
└── outputs/
    ├── PROJECT_STATE.md
    ├── bibliography/
    ├── glossary/
    ├── manuscript/
    └── units/

---

# Capas del Sistema

La arquitectura se organiza en cinco capas.

## Capa 1. Coordinación

Responsable de administrar el proyecto y orquestar el flujo de trabajo.

Componentes:

- Agents.

---

## Capa 2. Conocimiento

Responsable de proporcionar conocimiento especializado.

Componentes:

- Skills.

---

## Capa 3. Gobernanza

Responsable de imponer reglas obligatorias.

Componentes:

- Policies.

---

## Capa 4. Producción

Responsable de normalizar y almacenar los entregables.

Componentes:

- Templates.
- Outputs.

---

## Capa 5. Memoria y Estado

Responsable de mantener el contexto global del proyecto.

Componentes:

- outputs/PROJECT_STATE.md

---

# Flujo Arquitectónico

[GOBIERNO]
Policies (reglas obligatorias)
    ↓
[COORDINACIÓN]
Agents (toman decisiones)
    ↓ invoca
[CONOCIMIENTO]
Skills (proporcionan capacidades)
    ↓ aplica formato
[PRODUCCIÓN]
Templates (estructura de salida)
    ↓ genera
[ALMACENAMIENTO]
Outputs (entregables finales)

Las Policies gobiernan todo el sistema.

Los Agents coordinan el trabajo e invocan Skills.

Los Skills proporcionan conocimiento especializado.

Los Templates normalizan la salida.

Los Outputs almacenan los resultados.

---

# Flujo de Trabajo con Retroalimentación

El sistema NO es estrictamente lineal. Incluye ciclos de corrección.

[FASE 1: PLANIFICACIÓN]
1. curriculum_designer
   ↓
2. pedagogy_specialist
   ↓
3. chief_editor (APROBACIÓN HUMANA REQUERIDA)
   ↓
[FASE 2: PRODUCCIÓN ITERATIVA]
4. legal_writer (redacta borrador)
   ↓
5. legal_reviewer (revisa fundamento jurídico)
   ↓ si falla → regresa a paso 4
6. style_editor (unifica tono)
   ↓
7. citation_editor + glossary_editor (formatean)
   ↓
8. quality_auditor (audita calidad)
   ↓ si falla → regresa al paso correspondiente
   ↓ si aprueba → actualiza PROJECT_STATE.md
   ↓
[FASE 3: PUBLICACIÓN]
9. publishing_editor (ensambla versión final)

---

# Puntos de Intervención Humana (Human-in-the-Loop)

El sistema requiere aprobación humana en los siguientes puntos críticos:

1. Aprobación del índice global (después de curriculum_designer + pedagogy_specialist).
2. Aprobación de cada capítulo (después de quality_auditor).
3. Aprobación de la versión final (después de publishing_editor).
4. Resolución de conflictos entre agentes (cuando legal_reviewer y legal_writer discrepan).

---

# Dependencias Permitidas

## Agents

Pueden utilizar:

- Skills.
- Policies.
- Templates.
- outputs/PROJECT_STATE.md (solo lectura).

---

## Skills

Pueden consultar:

- Policies.

No pueden depender de otros Skills.

No pueden invocar Agents.

---

## Policies

No dependen de ningún componente.

Son independientes.

---

## Templates

No contienen lógica.

Solo estructura.

---

## Outputs

Son únicamente resultados.

Nunca contienen reglas.

---

# Dependencias Prohibidas

Queda prohibido:

- Agent → Agent (comunicación directa entre agentes).
- Skill → Agent.
- Skill → Skill.
- Policy → Agent.
- Policy → Skill.
- Output → Agent.
- Output → Skill.
- Modificar outputs/PROJECT_STATE.md manualmente.

Toda interacción deberá realizarse exclusivamente mediante el flujo definido.

---

# Protocolo de Comunicación entre Agentes

Los agentes NO se comunican directamente entre sí.

Toda comunicación se realiza mediante:

1. Entregables intermedios (archivos en outputs/).
2. Reportes de revisión (comentarios dentro del Markdown usando <!-- -->).
3. PROJECT_STATE.md (memoria compartida del proyecto).

---

# Gestión de Memoria y Contexto

El archivo outputs/PROJECT_STATE.md mantiene el estado global del proyecto.

Contiene:

1. Conceptos clave ya definidos.
2. Casos prácticos ya utilizados.
3. Abreviaturas y acrónimos establecidos.
4. Tono y estilo consolidado.
5. Versión actual del proyecto.
6. Capítulo en proceso.

Regla: Antes de iniciar la producción de un nuevo capítulo, el system prompt debe inyectar el contenido de PROJECT_STATE.md para mantener coherencia.

---

# Convenciones de Nomenclatura

Todos los archivos deberán cumplir:

- Nombre en minúsculas.
- Separación mediante "_".
- Extensión ".md".
- Un único propósito.
- Un único responsable.

Ejemplos:

legal_writer.md

quality_auditor.md

constitutional_law.md

---

# Control de Versiones

El sistema maneja versiones de entregables:

v0.1 - v0.4: Borradores internos (Agentes trabajando)
v0.5: Revisión cruzada (Legal Reviewer / Style Editor)
v0.9: Pre-prensa (Quality Auditor)
v1.0: Versión Publicada (Chief Editor / Publishing Editor)

Las versiones v1.0 quedan bloqueadas.

Cualquier actualización normativa futura generará una rama v1.1, v1.2, etc.

---

# Principios de Escalabilidad

Toda ampliación futura deberá cumplir:

- No modificar la arquitectura existente.
- No duplicar responsabilidades.
- Mantener compatibilidad con versiones anteriores.
- Respetar el principio de responsabilidad única.

---

# Control Arquitectónico

Antes de crear un nuevo archivo deberá verificarse:

- ¿Existe ya un archivo con esa responsabilidad?
- ¿Pertenece al directorio correcto?
- ¿Respeta la arquitectura?
- ¿Es reutilizable?
- ¿Evita duplicidad?

Si alguna respuesta es negativa, el archivo no deberá crearse.

---

# Mantenimiento

Las modificaciones futuras deberán limitarse a:

- Incorporar nuevos Agents.
- Incorporar nuevos Skills.
- Incorporar nuevas Policies.
- Incorporar nuevos Templates.

Nunca reorganizar la estructura de directorios.

---

# Reglas Inquebrantables del Sistema

1. Tolerancia Cero a Alucinaciones: Prohibido inventar artículos, sentencias, doctrina o datos.
2. Inmutabilidad de Policies: Ningún agente puede modificar archivos en policies/.
3. Formato de Salida Estricto: Todo output debe cumplir OUTPUT_FORMAT_POLICY.md.
4. Chunking Obligatorio: Todo contenido largo debe seguir CHUNKING_PROTOCOL.md.
5. Actualización de Memoria: PROJECT_STATE.md debe actualizarse al finalizar cada capítulo.

---

# Objetivo Final

La presente arquitectura constituye la base permanente del proyecto editorial. Su diseño busca garantizar orden, escalabilidad, reutilización y consistencia durante todo el ciclo de vida del libro, permitiendo que múltiples agentes especializados colaboren de forma coordinada sin duplicar funciones ni comprometer la calidad jurídica, académica o editorial de la obra.