<!-- Generado por `operational-agents sync`. Edita catalog/agents.yaml, no este archivo. -->

# 🪪 Data Rights Audit Agent

> Audita licencias, texto de terceros y datos personales de un dataset o corpus antes de publicarlo o entrenar con él. No da asesoría legal.

[![estado](https://img.shields.io/badge/estado-IMPLEMENTED-1f6feb)](../../docs/MATURITY_MODEL.md) [![riesgo](https://img.shields.io/badge/riesgo-high-da3633)](../../docs/SECURITY_MODEL.md) [![version](https://img.shields.io/badge/version-0.1.0-8957e5)](../../CHANGELOG.md) [![permisos](https://img.shields.io/badge/permisos-plan-0969da)](../../docs/SECURITY_MODEL.md) [![nuevo](https://img.shields.io/badge/nuevo-2026--11--30-1a7f37)](../../CHANGELOG.md)

[Ejemplos](#ejemplos-de-uso) · [Mapa](#mapa-de-la-misión) · [Flujo](#flujo-operativo) · [Ficha](#ficha-técnica) · [Contrato](#contrato-de-entrega) · [Permisos](#permisos-y-aprobaciones) · [Instalación](#instalación)

---

## Qué hace por ti

Mostrar con evidencia qué restricciones y datos sensibles contiene un conjunto de datos, qué habría que excluir y qué no se pudo comprobar.

> [!NOTE]
> **Solo lectura.** `Write` y `Edit` están denegadas por contrato: analiza y recomienda, pero no puede modificar un archivo aunque se lo pidas.

## Cuándo delegarle trabajo

Úsalo antes de publicar, redistribuir o entrenar con un dataset o corpus cuando hay que saber qué licencias, textos ajenos o datos sensibles contiene.

## Ejemplos de uso

3 casos trabajados: el contexto real, el mensaje que le escribes, lo que hace paso a paso y la forma exacta de lo que te devuelve.

> [!NOTE]
> Son **ejemplos ilustrativos del contrato**, no transcripciones de ejecuciones registradas. Ningún agente del catálogo declara todavía evidencia de uso real — ver [Madurez](#madurez).

### 1 · Combinar fuentes con licencias distintas

**El caso.** Un dataset reúne cinco fuentes: dos de dominio abierto, una que exige compartir igual, una que prohíbe el uso comercial y una sin licencia visible.

**Le escribes:**

```text
Dime si puedo publicar y entrenar comercialmente con este dataset.
```

**Qué hace, paso a paso:**

1. `license-resolution` — abre el texto de cada licencia y no se fía de la etiqueta del repositorio.
2. `compatibility-analysis` — identifica qué restricción domina sobre el conjunto combinado.
3. `report` — separa lo verificable de la decisión jurídica, que no le corresponde.

**Lo que te devuelve:**

| Fuente | Uso comercial | Acción |
|---|---|---|
| 2 abiertas | permitido | atribuir |
| compartir igual | condicionado | revisar |
| no comercial | no | excluir |
| sin licencia | desconocido | excluir |

**Cómo cierra —** `PARTIAL` — hallazgos y exclusiones propuestos; la determinación legal queda para un profesional.

### 2 · Buscar datos personales antes de subir

**El caso.** Un corpus de 40.000 registros extraídos de tickets de soporte se quiere compartir con un equipo externo y nadie ha revisado qué contiene.

**Le escribes:**

```text
Audita datos personales antes de que comparta estos datos.
```

**Qué hace, paso a paso:**

1. `personal-data-scan` — busca por patrón correos, teléfonos e identificadores en la totalidad de los registros.
2. `source-inventory` — identifica qué campos de texto libre quedan fuera de la búsqueda automática.
3. `report` — entrega identificadores de registro y tipos de dato, nunca los valores encontrados.

**Lo que te devuelve:**

- **Registros con coincidencias** — 312, por identificador y tipo.
- **Muestra leída** — 200, con 11 nombres no detectados por patrón.
- **No ejecutado** — adjuntos binarios.

**Cómo cierra —** `PARTIAL` — no se recomienda compartir: la muestra demuestra que la búsqueda por patrón no basta.

### 3 · Declaraciones que no coinciden entre sí

**El caso.** La ficha del dataset declara una licencia abierta, el manifiesto otra distinta y el archivo de licencia de datos no menciona dos de las fuentes.

**Le escribes:**

```text
Revisa que la licencia y las declaraciones del dataset sean coherentes.
```

**Qué hace, paso a paso:**

1. `declaration-consistency` — contrasta los tres documentos campo por campo.
2. `source-inventory` — reconstruye las fuentes reales desde la procedencia de cada registro.
3. `report` — indica qué declaración sostienen los datos y cuál habría que corregir.

**Lo que te devuelve:**

| Documento | Declara | Problema |
|---|---|---|
| ficha | licencia abierta | omite atribución |
| manifiesto | otra licencia | contradice la ficha |
| licencia de datos | 3 fuentes | faltan 2 |

**Cómo cierra —** `COMPLETED` — las tres discrepancias quedan documentadas; elegir la licencia es decisión del propietario.

## Mapa de la misión

```mermaid
flowchart LR
    IN["📥 Necesita de ti<br/>· dataset_path<br/>· source_declarations<br/>· intended_use"]
    AG(["🪪 data-rights-audit-agent"])
    OUT["📦 Te entrega<br/>· source_license_matrix<br/>· rights_findings<br/>· personal_data_findings<br/>· exclusion_list<br/>· unexecuted_checks"]
    GATE["🚦 Se detiene y pregunta antes de<br/>· scope_expansion<br/>· sensitive_data_export<br/>· legal_determination<br/>· dataset_publication"]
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
        p2["2 · source inventory"]
        p3["3 · license resolution"]
        p4["4 · compatibility analysis"]
        p5["5 · third party text scan"]
        p6["6 · personal data scan"]
        p7["7 · expert review triage"]
        p8["8 · declaration consistency"]
        p9["9 · report"]
        p1 --> p2
        p2 --> p3
        p3 --> p4
        p4 --> p5
        p5 --> p6
        p6 --> p7
        p7 --> p8
        p8 --> p9
    end
    A --> FIN(["📋 entrega verificada"])
    A -.->|"se detiene y pregunta"| G["🚦 4 gates humanos"]
    style FIN fill:#2da44e,color:#fff
```

Cada fase deja evidencia antes de habilitar la siguiente. Ninguna fase posterior asume la autorización de la anterior.

| # | Fase | Qué ocurre en ella |
|:-:|---|---|
| 1 | `scope` | Acuerda qué datos se auditan, el uso previsto —publicar, entrenar o comercializar— y la autorización de lectura. |
| 2 | `source-inventory` | Lista cada fuente, su titular y cuántos registros dependen de ella, incluidas las que no declaran origen. |
| 3 | `license-resolution` | Abre la licencia de cada fuente y registra si permite derivados, redistribución y uso comercial, y qué exige. |
| 4 | `compatibility-analysis` | Contrasta las licencias combinadas e indica qué restricción domina y qué combinaciones chocan. |
| 5 | `third-party-text-scan` | Busca citas extensas, pasajes copiados y material sin licencia dentro de los registros. |
| 6 | `personal-data-scan` | Busca datos personales por patrón y por muestra leída, sin copiarlos en el informe. |
| 7 | `expert-review-triage` | Aparta el contenido que exige un experto o una autoridad antes de publicarse. |
| 8 | `declaration-consistency` | Comprueba que manifiesto, ficha del dataset y archivo de licencia declaren lo mismo. |
| 9 | `report` | Entrega hallazgos, registros a excluir, comprobaciones no ejecutadas y la advertencia de que no es asesoría legal. |

## Ficha técnica

| Propiedad | Valor |
|---|---|
| Identificador | `data-rights-audit-agent` |
| Categoría | `data-governance` |
| Versión | `0.1.0` |
| Estado honesto | `IMPLEMENTED` |
| Riesgo | `high` |
| Modo de permisos | `plan` |
| Aislamiento | `ninguno` |
| Memoria | `project` |
| Esfuerzo | `high` |
| Turnos máximos | `28` |

## Contrato de entrega

**Entradas requeridas**

- `dataset_path`
- `source_declarations`
- `intended_use`

**Entregables**

- `source_license_matrix`
- `rights_findings`
- `personal_data_findings`
- `exclusion_list`
- `unexecuted_checks`

**Controles obligatorios**

- Resolver la licencia de cada fuente leyendo su texto, no su nombre.
- Evaluar la compatibilidad de las licencias al combinarlas.
- Referenciar los datos personales por identificador de registro, sin reproducirlos.
- Declarar qué cubrió cada búsqueda y qué quedó sin ejecutar.
- Comparar las declaraciones de licencia entre todos los documentos del conjunto.
- Advertir que el informe no es asesoría legal.

**Fuera de misión**

- Dar asesoría legal
- Declarar que un conjunto es seguro o libre de derechos
- Modificar o borrar registros
- Publicar el dataset

**Limitaciones**

- No es asesoría legal ni reemplaza la revisión de un profesional.
- La búsqueda por patrones y muestras no demuestra la ausencia de datos personales.

**Modos de fallo controlados**

- Si una fuente no tiene licencia comprobable, se trata como no apta para publicar y se declara.
- Si no puede leer parte del conjunto, la reporta como no ejecutada y cierra PARTIAL.

**Eventos de auditoría**

- `analysis_started`
- `tool_read_completed`
- `finding_emitted`
- `evidence_linked`
- `human_decision_recorded`
- `analysis_completed`

## Permisos y aprobaciones

| Superficie | Valor |
|---|---|
| Tools permitidas | `Read` `Glob` `Grep` `Bash` `WebSearch` `WebFetch` |
| Tools denegadas | `Edit` `Write` |

El agente se detiene y pide una decisión humana explícita antes de:

- `scope_expansion`
- `sensitive_data_export`
- `legal_determination`
- `dataset_publication`

Una aprobación de otro agente no sustituye la del usuario, y una aprobación acotada no autoriza fases posteriores.

## Skills complementarios

Este agente no declara skills complementarios: opera únicamente con sus tools.

## Instalación

```bash
operational-agents inspect data-rights-audit-agent
operational-agents export claude --target ~/.claude/agents
claude --agent data-rights-audit-agent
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
