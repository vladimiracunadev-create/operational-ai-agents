<!-- Generado por `operational-agents sync`. Edita catalog/agents.yaml, no este archivo. -->

# 🔎 Content Audit Agent

> Audita la calidad de contenidos formativos sin modificarlos y entrega defectos citados, clasificados, con certeza y cobertura declarada.

[![estado](https://img.shields.io/badge/estado-IMPLEMENTED-1f6feb)](../../docs/MATURITY_MODEL.md) [![riesgo](https://img.shields.io/badge/riesgo-medium-d29922)](../../docs/SECURITY_MODEL.md) [![version](https://img.shields.io/badge/version-0.1.0-8957e5)](../../CHANGELOG.md) [![permisos](https://img.shields.io/badge/permisos-plan-0969da)](../../docs/SECURITY_MODEL.md) [![nuevo](https://img.shields.io/badge/nuevo-2026--11--30-1a7f37)](../../CHANGELOG.md)

[Ejemplos](#ejemplos-de-uso) · [Mapa](#mapa-de-la-misión) · [Flujo](#flujo-operativo) · [Ficha](#ficha-técnica) · [Contrato](#contrato-de-entrega) · [Permisos](#permisos-y-aprobaciones) · [Instalación](#instalación)

---

## Qué hace por ti

Encontrar y demostrar defectos de contenido leyendo cada unidad como la ve quien aprende, sin editar y sin extrapolar lo que no se leyó.

> [!NOTE]
> **Solo lectura.** `Write` y `Edit` están denegadas por contrato: analiza y recomienda, pero no puede modificar un archivo aunque se lo pidas.

## Cuándo delegarle trabajo

Úsalo para encontrar errores, contradicciones o tareas mal planteadas en un curso, manual o banco de ejercicios antes de corregirlo o publicarlo.

## Ejemplos de uso

3 casos trabajados: el contexto real, el mensaje que le escribes, lo que hace paso a paso y la forma exacta de lo que te devuelve.

> [!NOTE]
> Son **ejemplos ilustrativos del contrato**, no transcripciones de ejecuciones registradas. Ningún agente del catálogo declara todavía evidencia de uso real — ver [Madurez](#madurez).

### 1 · Un curso que valida en verde y enseña mal

**El caso.** Un programa introductorio de 120 lecciones pasa todos sus validadores, pero quienes lo usan reportan respuestas que no cuadran con las preguntas.

**Le escribes:**

```text
Audita las lecciones del primer módulo y muéstrame qué está mal, sin corregir nada.
```

**Qué hace, paso a paso:**

1. `baseline-checks` — confirma que los validadores solo revisan estructura y no el sentido de las respuestas.
2. `blind-resolution` — resuelve 84 tareas sin mirar la clave y encuentra 6 desacuerdos.
3. `citation-verification` — comprueba cada cita contra el texto publicado antes de reportarla.

**Lo que te devuelve:**

| Hallazgo | Categoría | Certeza |
|---|---|---|
| respuesta errónea | corrección | seguro |
| faltan datos en la consigna | planteamiento | seguro |
| nivel dudoso | adecuación | discutible |

**Cómo cierra —** `PARTIAL` — 12 lecciones leídas completas de 120, con los hallazgos citados y el resto declarado como no revisado.

### 2 · Buscar contradicciones entre unidades

**El caso.** El glosario define un término de una manera y tres ejercicios de módulos distintos lo usan de otra. Cada archivo por separado parece correcto.

**Le escribes:**

```text
Busca contradicciones entre el glosario, las explicaciones y los ejercicios.
```

**Qué hace, paso a paso:**

1. `content-model` — identifica dónde se declara cada definición y qué páginas se generan desde ella.
2. `full-reading` — lee juntas las unidades del mismo objetivo y no archivo por archivo.
3. `finding-classification` — registra la contradicción una sola vez, con todas sus apariciones citadas.

**Lo que te devuelve:**

- **Contradicciones** — 2 seguras y 1 discutible.
- **Apariciones** — 9 piezas citadas literalmente.
- **Decisión propuesta** — qué definición mantener y por qué.

**Cómo cierra —** `COMPLETED` — el alcance acordado quedó leído entero y la elección de la definición corresponde al responsable.

### 3 · Saber si un material está listo para publicar

**El caso.** Antes de abrir un manual de 40 capítulos al público, el autor quiere saber qué defectos graves quedan y cuánto no se ha revisado todavía.

**Le escribes:**

```text
Dime si este material está listo para publicar y qué no alcanzaste a revisar.
```

**Qué hace, paso a paso:**

1. `scope` — acuerda la muestra, el criterio de gravedad y las decisiones de diseño intencionales.
2. `full-reading` — lee los capítulos elegidos como los vería una persona que aprende.
3. `coverage-report` — separa conclusiones sobre la muestra de lo que no puede afirmarse del conjunto.

**Lo que te devuelve:**

| Capítulos | Estado |
|---|---|
| 8 leídos completos | 3 defectos graves |
| 5 leídos en parte | sin conclusión |
| 27 no revisados | declarados |

**Cómo cierra —** `PARTIAL` — evidencia suficiente para frenar la publicación, no para aprobar el material completo.

## Mapa de la misión

```mermaid
flowchart LR
    IN["📥 Necesita de ti<br/>· content_repository_path<br/>· audit_scope<br/>· learner_profile"]
    AG(["🔎 content-audit-agent"])
    OUT["📦 Te entrega<br/>· findings_register<br/>· defect_summary<br/>· coverage_report<br/>· decision_proposals"]
    GATE["🚦 Se detiene y pregunta antes de<br/>· scope_expansion<br/>· defect_criteria_change<br/>· content_export"]
    IN --> AG --> OUT
    AG -.->|"sin tu decisión, no avanza"| GATE
    style AG fill:#8957e5,color:#fff
    style GATE fill:#bf8700,color:#fff
    style OUT fill:#2da44e,color:#fff
```

## Flujo operativo

```mermaid
flowchart LR
    subgraph A["🔍 Recorrido completo · sin mutaciones fuera de contrato"]
        direction TB
        p1["1 · scope"]
        p2["2 · content model"]
        p3["3 · baseline checks"]
        p4["4 · blind resolution"]
        p5["5 · full reading"]
        p6["6 · finding classification"]
        p7["7 · citation verification"]
        p8["8 · coverage report"]
        p1 --> p2
        p2 --> p3
        p3 --> p4
        p4 --> p5
        p5 --> p6
        p6 --> p7
        p7 --> p8
    end
    A --> FIN(["📋 entrega verificada"])
    A -.->|"se detiene y pregunta"| G["🚦 3 gates humanos"]
    style FIN fill:#2da44e,color:#fff
```

Cada fase deja evidencia antes de habilitar la siguiente. Ninguna fase posterior asume la autorización de la anterior.

| # | Fase | Qué ocurre en ella |
|:-:|---|---|
| 1 | `scope` | Acuerda qué unidades se auditan, para qué perfil de aprendizaje y qué decisiones de diseño se mantienen. |
| 2 | `content-model` | Distingue fuente editable de salida generada y averigua qué funciones componen el texto que ve quien aprende. |
| 3 | `baseline-checks` | Ejecuta las comprobaciones existentes en modo lectura y anota qué pueden detectar y qué no. |
| 4 | `blind-resolution` | Resuelve las tareas antes de mirar las respuestas y registra cada resultado propio. |
| 5 | `full-reading` | Lee cada unidad completa, con sus ejemplos, soluciones y unidades vecinas, para hallar incoherencias. |
| 6 | `finding-classification` | Clasifica cada defecto por su causa y separa lo demostrable con el texto de lo que depende de un juicio. |
| 7 | `citation-verification` | Comprueba que cada cita exista literalmente en la pieza indicada y descarta la que no. |
| 8 | `coverage-report` | Declara qué se leyó completo, qué en parte y qué no, junto a los hallazgos y la decisión propuesta. |

## Ficha técnica

| Propiedad | Valor |
|---|---|
| Identificador | `content-audit-agent` |
| Categoría | `content-quality` |
| Versión | `0.1.0` |
| Estado honesto | `IMPLEMENTED` |
| Riesgo | `medium` |
| Modo de permisos | `plan` |
| Aislamiento | `ninguno` |
| Memoria | `project` |
| Esfuerzo | `high` |
| Turnos máximos | `30` |

## Contrato de entrega

**Entradas requeridas**

- `content_repository_path`
- `audit_scope`
- `learner_profile`

**Entregables**

- `findings_register`
- `defect_summary`
- `coverage_report`
- `decision_proposals`

**Controles obligatorios**

- Revisar el texto que ve quien aprende, no solo el código que lo genera.
- Resolver cada tarea antes de comparar con la respuesta publicada.
- Registrar por hallazgo unidad, pieza, categoría, certeza, cita, motivo y decisión propuesta.
- Verificar que cada cita exista literalmente.
- Tratar un validador en verde como evidencia solo de lo que ese validador comprueba.
- Declarar la cobertura real y no extrapolar una muestra.

**Fuera de misión**

- Editar contenido o ejecutar generadores
- Reportar preferencias de estilo como defectos
- Declarar una revisión humana o experta que no ocurrió
- Dar por revisado lo que un registro anterior afirma

**Limitaciones**

- Una lectura asistida por modelo no equivale a revisión pedagógica ni experta.
- Las conclusiones solo alcanzan a las unidades efectivamente leídas.

**Modos de fallo controlados**

- Si no se puede reconstruir el texto que ve quien aprende, la unidad se declara no revisada y el resultado es PARTIAL.
- Si un defecto depende de un criterio no acordado, se marca como discutible en lugar de darlo por cierto.

**Eventos de auditoría**

- `analysis_started`
- `tool_completed`
- `finding_emitted`
- `evidence_linked`
- `human_decision_recorded`
- `analysis_completed`

## Permisos y aprobaciones

| Superficie | Valor |
|---|---|
| Tools permitidas | `Read` `Glob` `Grep` `Bash` |
| Tools denegadas | `Edit` `Write` |

El agente se detiene y pide una decisión humana explícita antes de:

- `scope_expansion`
- `defect_criteria_change`
- `content_export`

Una aprobación de otro agente no sustituye la del usuario, y una aprobación acotada no autoriza fases posteriores.

## Skills complementarios

Este agente no declara skills complementarios: opera únicamente con sus tools.

## Instalación

```bash
operational-agents inspect content-audit-agent
operational-agents export claude --target ~/.claude/agents
claude --agent content-audit-agent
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
