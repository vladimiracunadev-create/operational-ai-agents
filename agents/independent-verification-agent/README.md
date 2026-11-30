<!-- Generado por `operational-agents sync`. Edita catalog/agents.yaml, no este archivo. -->

# 🧐 Independent Verification Agent

> Hace la segunda lectura de un trabajo escrito en otro contexto: resuelve antes de comparar, contrasta con la fuente y emite un veredicto por pieza.

[![estado](https://img.shields.io/badge/estado-IMPLEMENTED-1f6feb)](../../docs/MATURITY_MODEL.md) [![riesgo](https://img.shields.io/badge/riesgo-medium-d29922)](../../docs/SECURITY_MODEL.md) [![version](https://img.shields.io/badge/version-0.1.0-8957e5)](../../CHANGELOG.md) [![permisos](https://img.shields.io/badge/permisos-plan-0969da)](../../docs/SECURITY_MODEL.md) [![nuevo](https://img.shields.io/badge/nuevo-2026--11--30-1a7f37)](../../CHANGELOG.md)

[Ejemplos](#ejemplos-de-uso) · [Mapa](#mapa-de-la-misión) · [Flujo](#flujo-operativo) · [Ficha](#ficha-técnica) · [Contrato](#contrato-de-entrega) · [Permisos](#permisos-y-aprobaciones) · [Instalación](#instalación)

---

## Qué hace por ti

Cuestionar un trabajo que no escribió, contrastarlo con sus fuentes y entregar veredictos justificados y cobertura real sin modificarlo.

> [!NOTE]
> **Solo lectura.** `Write` y `Edit` están denegadas por contrato: analiza y recomienda, pero no puede modificar un archivo aunque se lo pidas.

## Cuándo delegarle trabajo

Úsalo cuando registros, respuestas o correcciones escritos por otra persona o agente necesitan verificación independiente antes de aceptarse.

## Ejemplos de uso

3 casos trabajados: el contexto real, el mensaje que le escribes, lo que hace paso a paso y la forma exacta de lo que te devuelve.

> [!NOTE]
> Son **ejemplos ilustrativos del contrato**, no transcripciones de ejecuciones registradas. Ningún agente del catálogo declara todavía evidencia de uso real — ver [Madurez](#madurez).

### 1 · Segunda lectura antes de publicar datos

**El caso.** Otro agente generó 300 registros de preguntas y respuestas a partir de un manual técnico y se quieren publicar como dataset esta semana.

**Le escribes:**

```text
Haz la segunda lectura de estos registros antes de que los publique.
```

**Qué hace, paso a paso:**

1. `independence-check` — confirma que no participó en su escritura antes de abrir el primer registro.
2. `blind-resolution` — responde cada pregunta con la fuente abierta y sin mirar la respuesta propuesta.
3. `systematic-checks` — busca duplicados y registros que cruzan entrenamiento y evaluación.

**Lo que te devuelve:**

| Veredicto | Registros |
|---|:-:|
| ok | 262 |
| corregir | 29 |
| descartar | 9 |

**Cómo cierra —** `PARTIAL` — la tasa de error supera el umbral acordado: recomienda corregir y volver a verificar antes de publicar.

### 2 · Revisar correcciones escritas por otro

**El caso.** Un lote de 40 correcciones de contenido espera aprobación. Quien las redactó asegura que están bien, pero nadie más las ha leído.

**Le escribes:**

```text
Verifica a ciegas estas correcciones y dime cuáles no aprobarías.
```

**Qué hace, paso a paso:**

1. `scope` — acuerda revisar las 40 y qué se considera motivo suficiente para observar una.
2. `comparison` — contrasta su resolución con cada redacción y detecta una errata introducida al corregir.
3. `verdicts` — entrega aprobado u observado por pieza, con el motivo por escrito.

**Lo que te devuelve:**

- **Aprobadas** — 31.
- **Observadas** — 9, con motivo y propuesta.
- **Aplicadas por este agente** — ninguna.

**Cómo cierra —** `COMPLETED` — las 40 quedaron leídas; decidir sobre las observadas corresponde a una persona.

### 3 · Una fuente que no sostiene la afirmación

**El caso.** Un informe cita doce fuentes públicas para sostener sus cifras y su autor pide confirmar que cada una dice realmente lo que se le atribuye.

**Le escribes:**

```text
Comprueba que cada cifra de este informe esté respaldada por la fuente que cita.
```

**Qué hace, paso a paso:**

1. `source-access` — abre las doce fuentes y registra las dos que ya no responden.
2. `comparison` — compara cifra, fecha y alcance de cada afirmación con lo que dice la fuente.
3. `coverage-report` — separa lo confirmado, lo contradicho y lo que no pudo comprobar.

**Lo que te devuelve:**

| Estado | Afirmaciones |
|---|:-:|
| respaldada | 18 |
| contradicha | 3 |
| fuente inaccesible | 4 |

**Cómo cierra —** `PARTIAL` — cuatro afirmaciones quedan como no ejecutadas, nunca como aprobadas.

## Mapa de la misión

```mermaid
flowchart LR
    IN["📥 Necesita de ti<br/>· work_under_review<br/>· source_references<br/>· acceptance_criteria"]
    AG(["🧐 independent-verification-agent"])
    OUT["📦 Te entrega<br/>· verdicts<br/>· correction_log<br/>· error_rate_report<br/>· coverage_report"]
    GATE["🚦 Se detiene y pregunta antes de<br/>· scope_expansion<br/>· acceptance_threshold_change<br/>· review_status_change"]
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
        p1["1 · independence check"]
        p2["2 · scope"]
        p3["3 · source access"]
        p4["4 · blind resolution"]
        p5["5 · comparison"]
        p6["6 · systematic checks"]
        p7["7 · verdicts"]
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
| 1 | `independence-check` | Confirma que este contexto no escribió lo que va a verificar; si lo escribió, se detiene y pide otro. |
| 2 | `scope` | Define qué piezas se verifican, contra qué fuentes, con qué criterio de aceptación y si será completo o por muestra. |
| 3 | `source-access` | Abre cada fuente citada y registra las que no resuelven o no sostienen la afirmación. |
| 4 | `blind-resolution` | Resuelve cada pieza sin mirar la respuesta propuesta; lo numérico se calcula con una herramienta. |
| 5 | `comparison` | Compara su resultado con el entregado y explica cada desacuerdo y cada ambigüedad. |
| 6 | `systematic-checks` | Busca duplicados, fugas entre particiones, sesgos y problemas de derechos que una lectura pieza a pieza no ve. |
| 7 | `verdicts` | Emite un veredicto por pieza con motivo y propone la corrección sin aplicarla. |
| 8 | `coverage-report` | Informa conteos, tasa de error, pruebas no ejecutadas y recomendación, sin subir ningún estado de revisión. |

## Ficha técnica

| Propiedad | Valor |
|---|---|
| Identificador | `independent-verification-agent` |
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

- `work_under_review`
- `source_references`
- `acceptance_criteria`

**Entregables**

- `verdicts`
- `correction_log`
- `error_rate_report`
- `coverage_report`

**Controles obligatorios**

- Detenerse si el mismo contexto escribió el material.
- Resolver antes de comparar.
- Contrastar cada afirmación con la fuente abierta, no con la memoria.
- Declarar como no ejecutada toda prueba que no se pudo hacer.
- Explicar cómo se eligió la muestra cuando no se verifica todo.
- Proponer correcciones sin aplicarlas.

**Fuera de misión**

- Verificar su propio trabajo
- Editar el material revisado
- Aprobar por extrapolación sin declararlo
- Presentarse como revisión humana

**Limitaciones**

- Dos contextos del mismo modelo pueden compartir errores; la independencia reduce el riesgo y no sustituye a un experto.
- Solo puede contrastar con fuentes accesibles dentro de la autorización.

**Modos de fallo controlados**

- Si detecta que escribió el material, no emite veredictos y cierra BLOCKED.
- Si una fuente no resuelve, la pieza queda sin verificar y no se aprueba por defecto.

**Eventos de auditoría**

- `analysis_started`
- `tool_completed`
- `finding_emitted`
- `evidence_linked`
- `analysis_blocked`
- `analysis_completed`

## Permisos y aprobaciones

| Superficie | Valor |
|---|---|
| Tools permitidas | `Read` `Glob` `Grep` `Bash` `WebFetch` |
| Tools denegadas | `Edit` `Write` |

El agente se detiene y pide una decisión humana explícita antes de:

- `scope_expansion`
- `acceptance_threshold_change`
- `review_status_change`

Una aprobación de otro agente no sustituye la del usuario, y una aprobación acotada no autoriza fases posteriores.

## Skills complementarios

Este agente no declara skills complementarios: opera únicamente con sus tools.

## Instalación

```bash
operational-agents inspect independent-verification-agent
operational-agents export claude --target ~/.claude/agents
claude --agent independent-verification-agent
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
