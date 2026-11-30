"""Mapa «¿Cuál necesito?»: de la situación del lector al agente que la atiende.

Es un SVG autocontenido porque un diagrama con una caja por agente deja de
leerse en cuanto el catálogo crece. Los iconos e identificadores salen del
catálogo; aquí solo se declara a qué situación responde cada agente.
"""

from __future__ import annotations

from html import escape
from typing import Any

# Columnas → paneles → (agente, situación). El orden es el de lectura.
COLUMNS: list[list[tuple[str, str, list[tuple[str, str]]]]] = [
    [
        ("Código que ya existe", "#1f6feb", [
            ("repository-evolution-agent", "No sé si dice la verdad"),
            ("legacy-modernization-agent", "Corre sobre tecnología muerta"),
            ("product-evolution-agent", "Es un producto a medias"),
            ("documentation-coherence-agent", "La doc no cuadra con el código"),
            ("repository-documentation-agent", "Nadie lo ha documentado"),
        ]),
        ("Algo que se publica", "#8250df", [
            ("release-governance-agent", "Una versión por publicar"),
            ("portfolio-curator-agent", "Muchos repos sin orden"),
            ("portfolio-publication-agent", "Un sitio desactualizado"),
            ("professional-profile-agent", "Un perfil profesional"),
        ]),
        ("Algo que falló", "#cf222e", [
            ("incident-root-cause-agent", "Un incidente sin causa clara"),
            ("security-remediation-agent", "Hallazgos de seguridad"),
        ]),
    ],
    [
        ("Contenidos y datos", "#0a7d83", [
            ("content-audit-agent", "Hay que encontrar errores"),
            ("content-correction-agent", "Hay errores por corregir"),
            ("independent-verification-agent", "Falta una segunda lectura"),
            ("data-rights-audit-agent", "Datos antes de publicar"),
        ]),
        ("Búsqueda de trabajo", "#bf3989", [
            ("job-search-coordinator", "Que lleven toda mi búsqueda"),
            ("candidate-profile-agent", "Definir qué trabajo buscar"),
            ("job-application-agent", "Evaluar ofertas y postular"),
        ]),
    ],
    [
        ("Supervisión financiera", "#9a6700", [
            ("reconciliation-agent", "Los saldos no cuadran"),
            ("iam-audit-agent", "Permisos que revisar"),
            ("wallet-risk-agent", "Un retiro o dirección dudosa"),
            ("blockchain-monitoring-agent", "Confirmar algo on-chain"),
            ("trading-risk-agent", "Exposición y límites"),
            ("evidence-agent", "Custodiar evidencia"),
            ("timeline-agent", "Ordenar qué pasó y cuándo"),
            ("financial-root-cause-agent", "Un fallo financiero sin causa"),
            ("compliance-evidence-agent", "Demostrar un control"),
            ("executive-reporting-agent", "Explicarlo a quien decide"),
        ]),
        ("Formación", "#1a7f37", [
            ("learning-program-architect", "El curso todavía no existe"),
            ("curriculum-evolution-agent", "El curso existe y envejeció"),
        ]),
    ],
]

# La misión transversal no pertenece a ninguna columna: las cruza todas.
CROSS_CUTTING = ("repository-maintenance-coordinator", "¿Necesitas varios especialistas de código, release o contenidos? Este los coordina")

WIDTH = 900
MARGIN = 12
GAP = 12
COLUMN_WIDTH = (WIDTH - 2 * MARGIN - (len(COLUMNS) - 1) * GAP) // len(COLUMNS)
TITLE_HEIGHT = 44
HEADER_HEIGHT = 34
ROW_HEIGHT = 42
NEW_ROW_HEIGHT = 60
BANNER_HEIGHT = 56

STYLE = (
    "<style>"
    "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;fill:#1f2328}"
    ".title{font-size:18px;font-weight:700}"
    ".header{font-size:14px;font-weight:700;fill:#ffffff}"
    ".need{font-size:13.5px;font-weight:600}"
    ".id{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace;font-size:11px;fill:#57606a}"
    ".icon{font-size:16px}"
    ".new{font-size:9.5px;font-weight:700;letter-spacing:.3px;fill:#ffffff}"
    "</style>"
)


def mapped_agents() -> list[str]:
    """Identificadores presentes en el mapa, en orden de lectura."""
    ids = [aid for column in COLUMNS for _, _, rows in column for aid, _ in rows]
    return [*ids, CROSS_CUTTING[0]]


def _text(x: int, y: int, content: str, css: str) -> str:
    return f'<text x="{x}" y="{y}" class="{css}">{escape(content)}</text>'


def _row_height(agent: dict[str, Any]) -> int:
    return NEW_ROW_HEIGHT if "added" in agent else ROW_HEIGHT


def _panel_height(rows: list[tuple[str, str]], agents: dict[str, Any]) -> int:
    return HEADER_HEIGHT + sum(_row_height(agents[aid]) for aid, _ in rows) + 4


def render_decision_map(catalog: dict[str, Any]) -> str:
    agents = {agent["id"]: agent for agent in catalog["agents"]}
    mapped = mapped_agents()
    missing = sorted(set(agents) - set(mapped))
    unknown = sorted(set(mapped) - set(agents))
    if missing or unknown or len(mapped) != len(set(mapped)):
        raise ValueError(
            "El mapa de decisión no coincide con el catálogo; edite decision_map.py. "
            f"Sin situación: {missing}. Desconocidos: {unknown}."
        )

    columns_height = max(
        sum(_panel_height(rows, agents) for _, _, rows in column) + GAP * (len(column) - 1) for column in COLUMNS
    )
    banner_y = TITLE_HEIGHT + columns_height + GAP
    height = banner_y + BANNER_HEIGHT + MARGIN

    parts = [
        "<!-- Generado por `operational-agents sync`. Edita decision_map.py o el catálogo, no este archivo. -->",
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" '
        'role="img" aria-labelledby="titulo descripcion">',
        '<title id="titulo">¿Cuál necesito?</title>',
        f'<desc id="descripcion">Los {len(agents)} agentes del catálogo agrupados por la situación que atienden.</desc>',
        STYLE,
        f'<rect width="{WIDTH}" height="{height}" rx="12" fill="#f6f8fa" stroke="#d0d7de"/>',
        _text(MARGIN + 4, 29, "¿Qué tienes delante?", "title"),
    ]

    for index, column in enumerate(COLUMNS):
        x = MARGIN + index * (COLUMN_WIDTH + GAP)
        y = TITLE_HEIGHT
        for title, color, rows in column:
            panel = _panel_height(rows, agents)
            parts.append(f'<rect x="{x}" y="{y}" width="{COLUMN_WIDTH}" height="{panel}" rx="8" fill="#ffffff" stroke="{color}"/>')
            parts.append(
                f'<path d="M{x} {y + HEADER_HEIGHT}V{y + 8}a8 8 0 0 1 8-8H{x + COLUMN_WIDTH - 8}'
                f'a8 8 0 0 1 8 8V{y + HEADER_HEIGHT}Z" fill="{color}"/>'
            )
            parts.append(_text(x + 12, y + 22, title, "header"))
            row_y = y + HEADER_HEIGHT
            for number, (aid, need) in enumerate(rows):
                row_height = _row_height(agents[aid])
                added = agents[aid].get("added")
                if added:
                    parts.append(
                        f'<rect x="{x + 4}" y="{row_y + 2}" width="{COLUMN_WIDTH - 8}" height="{row_height - 4}" '
                        'rx="6" fill="#dafbe1"/>'
                    )
                if number:
                    parts.append(f'<path d="M{x + 12} {row_y}H{x + COLUMN_WIDTH - 12}" stroke="#eaeef2"/>')
                parts.append(_text(x + 10, row_y + 26, agents[aid]["icon"], "icon"))
                parts.append(_text(x + 38, row_y + 18, need, "need"))
                parts.append(_text(x + 38, row_y + 34, aid, "id"))
                if added:
                    parts.append(f'<rect x="{x + 38}" y="{row_y + 40}" width="122" height="14" rx="7" fill="#1a7f37"/>')
                    parts.append(_text(x + 46, row_y + 50, f"NUEVO · {added}", "new"))
                row_y += row_height
            y += panel + GAP

    aid, need = CROSS_CUTTING
    parts.append(
        f'<rect x="{MARGIN}" y="{banner_y}" width="{WIDTH - 2 * MARGIN}" height="{BANNER_HEIGHT}" rx="8" '
        'fill="#ffffff" stroke="#57606a" stroke-dasharray="5 4"/>'
    )
    parts.append(_text(MARGIN + 14, banner_y + 35, agents[aid]["icon"], "icon"))
    parts.append(_text(MARGIN + 44, banner_y + 24, need, "need"))
    parts.append(_text(MARGIN + 44, banner_y + 43, aid, "id"))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
