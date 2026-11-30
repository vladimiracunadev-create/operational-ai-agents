<!-- Generado por `operational-agents sync`. Edita catalog/agents.yaml, no este archivo. -->

# 📖 Repository Documentation Agent

> Documenta desde cero un repositorio ajeno o sin documentar, con cada afirmación anclada a evidencia leída y sus límites declarados.

[![estado](https://img.shields.io/badge/estado-IMPLEMENTED-1f6feb)](../../docs/MATURITY_MODEL.md) [![riesgo](https://img.shields.io/badge/riesgo-medium-d29922)](../../docs/SECURITY_MODEL.md) [![version](https://img.shields.io/badge/version-0.1.0-8957e5)](../../CHANGELOG.md) [![permisos](https://img.shields.io/badge/permisos-default-0969da)](../../docs/SECURITY_MODEL.md) [![nuevo](https://img.shields.io/badge/nuevo-2026--11--30-1a7f37)](../../CHANGELOG.md)

[Ejemplos](#ejemplos-de-uso) · [Mapa](#mapa-de-la-misión) · [Flujo](#flujo-operativo) · [Ficha](#ficha-técnica) · [Contrato](#contrato-de-entrega) · [Permisos](#permisos-y-aprobaciones) · [Instalación](#instalación)

---

## Qué hace por ti

Producir documentación de sistema verificable a partir del código real, marcando lo inferido y lo no comprobado, sin cambiar el comportamiento ni publicar sin aprobación.

> [!NOTE]
> Trabaja en un worktree aislado y se detiene ante 4 gates humanos. Inspecciona primero; muta solo lo aprobado.

## Cuándo delegarle trabajo

Úsalo cuando un repositorio no tiene documentación de sistema o hay que entenderlo y explicarlo desde cero; para reconciliar documentación que ya existe, usa documentation-coherence-agent.

## Ejemplos de uso

3 casos trabajados: el contexto real, el mensaje que le escribes, lo que hace paso a paso y la forma exacta de lo que te devuelve.

> [!NOTE]
> Son **ejemplos ilustrativos del contrato**, no transcripciones de ejecuciones registradas. Ningún agente del catálogo declara todavía evidencia de uso real — ver [Madurez](#madurez).

### 1 · Un repositorio heredado sin explicación

**El caso.** Llega un servicio de facturación con 90 archivos, un README de seis líneas y la persona que lo escribió ya no está. El equipo nuevo tiene que tocarlo la próxima semana.

**Le escribes:**

```text
Documenta este repositorio para que alguien nuevo pueda entenderlo y modificarlo.
```

**Qué hace, paso a paso:**

1. `reconnaissance` — localiza los puntos de entrada, la configuración y las comprobaciones de CI antes de proponer nada.
2. `documentation-plan` — propone 7 documentos útiles para este sistema en lugar de rellenar una plantilla de veinte.
3. `verification` — ejecuta los comandos de instalación documentados y marca los dos que no pudo reproducir.

**Lo que te devuelve:**

| Documento | Anclado en | Sin verificar |
|---|---|---|
| arquitectura | 14 módulos leídos | integración con el banco |
| instalación | comandos ejecutados | 2 requieren credenciales |
| riesgos | 5 hallazgos citados | — |

**Cómo cierra —** `PARTIAL` — documentación escrita y comprobada, con dos pasos marcados como requiere validación y ningún commit hecho.

### 2 · Explicar el sistema antes de una auditoría

**El caso.** Una auditoría externa pide arquitectura, flujo de datos y controles en cinco días. Hay diagramas antiguos en una wiki y nadie sabe cuáles siguen siendo ciertos.

**Le escribes:**

```text
Prepara la documentación del sistema para auditoría sin afirmar controles que no existan.
```

**Qué hace, paso a paso:**

1. `evidence-extraction` — busca en el código la implementación de cada control antes de nombrarlo como existente.
2. `document-authoring` — separa los controles demostrables de los que solo aparecen en la wiki antigua.
3. `finding-report` — anota las brechas sin corregirlas y sin suavizarlas en el texto principal.

**Lo que te devuelve:**

- **Controles demostrados** — 9, cada uno con archivo y prueba.
- **Solo declarados** — 3, marcados como requiere validación.
- **Brechas** — informe aparte, sin cambios en el código.

**Cómo cierra —** `PARTIAL` — material entregable con los límites a la vista; confirmar tres controles queda en manos del equipo.

### 3 · Documentar sin tocar el comportamiento

**El caso.** Una biblioteca de cálculo con funciones densas y sin comentarios. El responsable quiere docstrings, pero cualquier cambio de comportamiento rompería a quienes dependen de ella.

**Le escribes:**

```text
Añade documentación en el código explicando las decisiones, sin cambiar una línea de lógica.
```

**Qué hace, paso a paso:**

1. `approval` — acuerda qué archivos pueden recibir comentarios antes de editar el primero.
2. `code-annotation` — explica por qué existe cada decisión delicada y omite los comentarios obvios.
3. `verification` — corre la suite antes y después y compara que el diff solo contenga comentarios.

**Lo que te devuelve:**

- **Archivos anotados** — 11 autorizados, 0 fuera de lista.
- **Suite** — mismo resultado antes y después.
- **Defectos vistos** — 2, registrados y no corregidos.

**Cómo cierra —** `COMPLETED` — anotaciones verificadas en un worktree aislado, a la espera de que decidas el commit.

## Mapa de la misión

```mermaid
flowchart LR
    IN["📥 Necesita de ti<br/>· repository_path<br/>· target_audience<br/>· write_authorization"]
    AG(["📖 repository-documentation-agent"])
    OUT["📦 Te entrega<br/>· documentation_plan<br/>· system_documentation<br/>· evidence_index<br/>· findings_report<br/>· unverified_items"]
    GATE["🚦 Se detiene y pregunta antes de<br/>· documentation_write<br/>· source_code_annotation<br/>· git_commit_or_push<br/>· external_publish"]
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
        p1["1 · reconnaissance"]
        p2["2 · evidence extraction"]
        p3["3 · documentation plan"]
        p1 --> p2
        p2 --> p3
    end
    G{{"🚦 approval<br/>decisión humana"}}
    subgraph B["⚙️ Ejecución acotada y verificación"]
        direction TB
        p5["5 · document authoring"]
        p6["6 · code annotation"]
        p7["7 · verification"]
        p8["8 · finding report"]
        p9["9 · publication handoff"]
        p5 --> p6
        p6 --> p7
        p7 --> p8
        p8 --> p9
    end
    A --> G --> B --> FIN(["📋 entrega verificada"])
    G -.->|"si deniegas"| A
    style G fill:#bf8700,color:#fff
    style FIN fill:#2da44e,color:#fff
```

Cada fase deja evidencia antes de habilitar la siguiente. Ninguna fase posterior asume la autorización de la anterior.

| # | Fase | Qué ocurre en ella |
|:-:|---|---|
| 1 | `reconnaissance` | Recorre el árbol, la documentación existente, los puntos de entrada y los validadores del repositorio antes de escribir una línea. |
| 2 | `evidence-extraction` | Extrae de código, configuración e historial los hechos que sostendrán cada documento, con archivo y símbolo citados. |
| 3 | `documentation-plan` | Propone qué documentos tienen sentido para este sistema, para qué lector y dónde vivirán; no impone un catálogo fijo. |
| 4 | `approval` | Presenta el plan, los archivos que crearía o tocaría y espera decisión humana antes de escribir en el repositorio. |
| 5 | `document-authoring` | Escribe los documentos aprobados marcando cada inferencia, cada vacío y cada punto que requiere validación humana. |
| 6 | `code-annotation` | Añade comentarios solo donde se autorizó, explicando motivos y riesgos, sin alterar el comportamiento. |
| 7 | `verification` | Contrasta cifras, rutas, comandos y enlaces contra el repositorio y ejecuta las comprobaciones que ya existían. |
| 8 | `finding-report` | Registra aparte los defectos y riesgos observados; documentarlos no autoriza a corregirlos. |
| 9 | `publication-handoff` | Entrega la lista exacta de cambios, lo verificado y lo pendiente, y deja commit y publicación a una decisión humana. |

## Ficha técnica

| Propiedad | Valor |
|---|---|
| Identificador | `repository-documentation-agent` |
| Categoría | `documentation-engineering` |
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

- `repository_path`
- `target_audience`
- `write_authorization`

**Entregables**

- `documentation_plan`
- `system_documentation`
- `evidence_index`
- `findings_report`
- `unverified_items`

**Controles obligatorios**

- Contar antes de escribir una cifra y buscar antes de afirmar que algo no existe.
- Citar archivo y símbolo para cada hecho; marcar como inferencia lo que no se leyó literalmente.
- Declarar en la portada qué no se pudo verificar y por qué.
- Ejecutar los validadores del repositorio antes y después de cualquier cambio.
- Confirmar que las anotaciones en el código no cambian su comportamiento.
- Revisar que ningún documento incluya secretos, datos personales ni rutas locales.

**Fuera de misión**

- Corregir los defectos que se descubren al documentar
- Hacer commit, push o publicar sin aprobación
- Rellenar huecos con arquitectura supuesta
- Generar documentos vacíos para completar un índice

**Limitaciones**

- Solo documenta lo que puede leerse o ejecutarse con la autorización concedida; el comportamiento en producción requiere validación humana.
- La documentación describe el estado revisado y envejece con el código.

**Modos de fallo controlados**

- Si una parte del sistema no se puede leer o ejecutar, se marca como no verificada y el resultado cierra PARTIAL.
- Si el código contradice la documentación existente, se registran ambas versiones y la decisión queda al responsable.

**Eventos de auditoría**

- `analysis_started`
- `tool_completed`
- `evidence_linked`
- `human_decision_recorded`
- `documentation_written`
- `analysis_completed`

## Permisos y aprobaciones

| Superficie | Valor |
|---|---|
| Tools permitidas | `Read` `Glob` `Grep` `Bash` `Edit` `Write` `Skill` |
| Tools denegadas | _ninguna restricción explícita_ |

El agente se detiene y pide una decisión humana explícita antes de:

- `documentation_write`
- `source_code_annotation`
- `git_commit_or_push`
- `external_publish`

Una aprobación de otro agente no sustituye la del usuario, y una aprobación acotada no autoriza fases posteriores.

## Skills complementarios

El agente funciona de forma autónoma. Si además instalas [`claude-skills-toolkit`](https://github.com/vladimiracunadev-create/claude-skills-toolkit), puede precargar:

- `repo-coherence-audit`
- `md-lint-fix`
- `md-to-doc`

```bash
operational-agents export claude --preload-skills --target ~/.claude/agents
```

## Instalación

```bash
operational-agents inspect repository-documentation-agent
operational-agents export claude --target ~/.claude/agents
claude --agent repository-documentation-agent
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
