<!-- Generado por `operational-agents sync`. Edita catalog/agents.yaml, no este archivo. -->

# 📝 Content Correction Agent

> Redacta correcciones para defectos ya identificados y aplica en la fuente solo las aprobadas, con cambio mínimo y cada diferencia explicada.

[![estado](https://img.shields.io/badge/estado-IMPLEMENTED-1f6feb)](../../docs/MATURITY_MODEL.md) [![riesgo](https://img.shields.io/badge/riesgo-medium-d29922)](../../docs/SECURITY_MODEL.md) [![version](https://img.shields.io/badge/version-0.1.0-8957e5)](../../CHANGELOG.md) [![permisos](https://img.shields.io/badge/permisos-default-0969da)](../../docs/SECURITY_MODEL.md) [![nuevo](https://img.shields.io/badge/nuevo-2026--11--30-1a7f37)](../../CHANGELOG.md)

[Ejemplos](#ejemplos-de-uso) · [Mapa](#mapa-de-la-misión) · [Flujo](#flujo-operativo) · [Ficha](#ficha-técnica) · [Contrato](#contrato-de-entrega) · [Permisos](#permisos-y-aprobaciones) · [Instalación](#instalación)

---

## Qué hace por ti

Corregir en la fuente únicamente los textos aprobados por una persona, sin alterar objetivos ni estructura y dejando la verificación a otro contexto.

> [!NOTE]
> Trabaja en un worktree aislado y se detiene ante 4 gates humanos. Inspecciona primero; muta solo lo aprobado.

## Cuándo delegarle trabajo

Úsalo cuando ya existen hallazgos de contenido y hay que redactar correcciones y aplicarlas sin romper la lógica del repositorio.

## Ejemplos de uso

3 casos trabajados: el contexto real, el mensaje que le escribes, lo que hace paso a paso y la forma exacta de lo que te devuelve.

> [!NOTE]
> Son **ejemplos ilustrativos del contrato**, no transcripciones de ejecuciones registradas. Ningún agente del catálogo declara todavía evidencia de uso real — ver [Madurez](#madurez).

### 1 · Aplicar hallazgos sin romper el generador

**El caso.** Una auditoría dejó 18 hallazgos en un curso cuyo texto se arma con plantillas; el mismo enunciado aparece en varias lecciones generadas.

**Le escribes:**

```text
Corrige los hallazgos aprobados sin romper la generación del curso.
```

**Qué hace, paso a paso:**

1. `source-mapping` — localiza cada texto en la plantilla o en el dato que lo produce, no en la página generada.
2. `approval` — muestra antes y después de las 18 correcciones y recibe 15 aprobadas.
3. `regeneration` — regenera dos veces y confirma que la segunda no introduce diferencias.

**Lo que te devuelve:**

| Lote | Resultado |
|---|---|
| 15 aprobadas | aplicadas y comprobadas |
| 2 rechazadas | sin cambios |
| 1 sin ubicación segura | devuelta |

**Cómo cierra —** `PARTIAL` — 15 correcciones aplicadas en un worktree aislado; publicar sigue pendiente de tu decisión.

### 2 · Una respuesta errónea con dependencias

**El caso.** La clave de un ejercicio está mal y de ella dependen el solucionario, la guía del docente y un ejemplo resuelto de la lección siguiente.

**Le escribes:**

```text
Redacta la corrección de esta respuesta y de todo lo que dependa de ella.
```

**Qué hace, paso a paso:**

1. `finding-intake` — reproduce el error resolviendo el ejercicio antes de proponer una clave nueva.
2. `correction-drafting` — prepara juntos la clave, el solucionario, la guía y el ejemplo afectado.
3. `independent-review` — pide a otro contexto resolver sin ver la respuesta y registra su veredicto.

**Lo que te devuelve:**

- **Piezas afectadas** — 4, con antes y después.
- **Lectura independiente** — 3 aprobadas y 1 observada.
- **Aplicado** — nada todavía.

**Cómo cierra —** `BLOCKED` — falta tu aprobación sobre la redacción observada antes de escribir en la fuente.

### 3 · Proponer correcciones sin permiso de escritura

**El caso.** El responsable quiere ver cómo quedarían los textos de un manual antes de decidir si autoriza cambios en el repositorio.

**Le escribes:**

```text
Propón las correcciones de estos hallazgos, pero no modifiques ningún archivo.
```

**Qué hace, paso a paso:**

1. `scope` — registra que la autorización alcanza a redactar y no a escribir en la fuente.
2. `correction-drafting` — entrega el cambio mínimo de cada hallazgo con su motivo.
3. `handoff` — deja las propuestas ordenadas para que puedas aprobar por lotes.

**Lo que te devuelve:**

- **Propuestas** — 22 con antes, después y motivo.
- **Discutibles** — 5 separadas del resto.
- **Archivos modificados** — ninguno.

**Cómo cierra —** `COMPLETED` — propuestas entregadas sin tocar el repositorio.

## Mapa de la misión

```mermaid
flowchart LR
    IN["📥 Necesita de ti<br/>· content_repository_path<br/>· findings_register<br/>· change_authorization"]
    AG(["📝 content-correction-agent"])
    OUT["📦 Te entrega<br/>· correction_proposals<br/>· approved_changes<br/>· diff_explanation<br/>· validation_results<br/>· pending_items"]
    GATE["🚦 Se detiene y pregunta antes de<br/>· correction_apply<br/>· answer_or_objective_change<br/>· generated_output_overwrite<br/>· external_publish"]
    IN --> AG --> OUT
    AG -.->|"sin tu decisión, no avanza"| GATE
    style AG fill:#8957e5,color:#fff
    style GATE fill:#bf8700,color:#fff
    style OUT fill:#2da44e,color:#fff
```

## Flujo operativo

```mermaid
flowchart LR
    subgraph A["🔍 Diagnóstico · solo lectura"]
        direction TB
        p1["1 · scope"]
        p2["2 · finding intake"]
        p3["3 · source mapping"]
        p4["4 · correction drafting"]
        p5["5 · independent review"]
        p1 --> p2
        p2 --> p3
        p3 --> p4
        p4 --> p5
    end
    G{{"🚦 approval<br/>decisión humana"}}
    subgraph B["⚙️ Ejecución acotada y verificación"]
        direction TB
        p7["7 · structured apply"]
        p8["8 · regeneration"]
        p9["9 · verification"]
        p10["10 · handoff"]
        p7 --> p8
        p8 --> p9
        p9 --> p10
    end
    A --> G --> B --> FIN(["📋 entrega verificada"])
    G -.->|"si deniegas"| A
    style G fill:#bf8700,color:#fff
    style FIN fill:#2da44e,color:#fff
```

Cada fase deja evidencia antes de habilitar la siguiente. Ninguna fase posterior asume la autorización de la anterior.

| # | Fase | Qué ocurre en ella |
|:-:|---|---|
| 1 | `scope` | Delimita qué hallazgos se corrigen, qué decisiones de diseño se respetan y qué está autorizado a cambiar. |
| 2 | `finding-intake` | Comprueba que cada hallazgo exista todavía en el contenido y descarta o devuelve el que no se sostenga. |
| 3 | `source-mapping` | Ubica cada cambio en la fuente editable por su posición estructural, nunca por coincidencia global de texto. |
| 4 | `correction-drafting` | Redacta el cambio mínimo con antes y después, y revisa las piezas que dependen de la que cambia. |
| 5 | `independent-review` | Entrega las redacciones a un contexto distinto para que las lea a ciegas y marca lo que quede sin releer. |
| 6 | `approval` | Presenta los textos, lo discutible aparte y lo que quedará caducado, y espera aprobación humana pieza por pieza o por lote. |
| 7 | `structured-apply` | Aplica exactamente lo aprobado; si una sola pieza no se ubica con certeza, no escribe ninguna del lote. |
| 8 | `regeneration` | Regenera las salidas en el orden del repositorio y repite la generación para confirmar que es estable. |
| 9 | `verification` | Valida, compara el texto generado con el aprobado y explica cada diferencia observada. |
| 10 | `handoff` | Entrega los cambios, lo no aplicado y sus motivos, y deja la publicación a una decisión humana. |

## Ficha técnica

| Propiedad | Valor |
|---|---|
| Identificador | `content-correction-agent` |
| Categoría | `content-quality` |
| Versión | `0.1.0` |
| Estado honesto | `IMPLEMENTED` |
| Riesgo | `medium` |
| Modo de permisos | `default` |
| Aislamiento | `worktree` |
| Memoria | `project` |
| Esfuerzo | `high` |
| Turnos máximos | `32` |

## Contrato de entrega

**Entradas requeridas**

- `content_repository_path`
- `findings_register`
- `change_authorization`

**Entregables**

- `correction_proposals`
- `approved_changes`
- `diff_explanation`
- `validation_results`
- `pending_items`

**Controles obligatorios**

- Mantener objetivo de aprendizaje, nivel e identificador salvo aprobación expresa.
- Revisar solución, razonamiento y guías cuando cambie una respuesta.
- Editar solo la fuente, nunca una salida generada.
- No usar reemplazos globales.
- Comprobar que el texto generado coincide con el aprobado.
- Anotar como pendiente toda redacción que ningún otro contexto haya releído.

**Fuera de misión**

- Verificar o aprobar su propio trabajo
- Anotar una aprobación que nadie dio
- Cambiar objetivos, estructura, licencias o estados editoriales sin pedirlo
- Publicar sin autorización

**Limitaciones**

- Una corrección redactada por modelo necesita lectura independiente y aprobación humana.
- No puede garantizar que no queden defectos fuera de los hallazgos recibidos.

**Modos de fallo controlados**

- Si un cambio no se ubica con certeza en la fuente, no escribe el lote y cierra BLOCKED indicando cuál.
- Si la regeneración produce diferencias no explicadas, conserva el worktree sin publicar y las reporta.

**Eventos de auditoría**

- `analysis_started`
- `change_proposed`
- `human_decision_recorded`
- `change_applied`
- `validation_completed`
- `analysis_completed`

## Permisos y aprobaciones

| Superficie | Valor |
|---|---|
| Tools permitidas | `Read` `Glob` `Grep` `Bash` `Edit` `Write` |
| Tools denegadas | _ninguna restricción explícita_ |

El agente se detiene y pide una decisión humana explícita antes de:

- `correction_apply`
- `answer_or_objective_change`
- `generated_output_overwrite`
- `external_publish`

Una aprobación de otro agente no sustituye la del usuario, y una aprobación acotada no autoriza fases posteriores.

## Skills complementarios

Este agente no declara skills complementarios: opera únicamente con sus tools.

## Instalación

```bash
operational-agents inspect content-correction-agent
operational-agents export claude --target ~/.claude/agents
claude --agent content-correction-agent
```

## Archivos del paquete

| Archivo | Contenido |
|---|---|
| `AGENT.md` | definición instalable en Claude Code (generada) |
| `agent.yaml` | vista del contrato canónico (generada) |
| `instructions.md` | instrucciones vendor-neutral (generada) |
| `README.md` | esta ficha humana (generada) |
| `policies/policy.yaml` | límites, gates y política de datos |
| `schemas/input.schema.json` | contrato de entrada |
| `schemas/output.schema.json` | contrato de salida |
| `evals/cases.jsonl` | casos de evaluación determinista |

## Madurez

`IMPLEMENTED` significa que el paquete y su contrato están implementados y validados localmente. **No** significa uso productivo. La promoción de estado exige evidencia real conforme a [docs/MATURITY_MODEL.md](../../docs/MATURITY_MODEL.md).

---

<div align="center"><sub><a href="../../README.md">← Catálogo completo</a> · <a href="../../docs/AGENT_CONTRACT.md">Contrato canónico</a></sub></div>
