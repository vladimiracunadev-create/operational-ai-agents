"""Recorrido de la búsqueda de trabajo, de izquierda a derecha.

Es un SVG con pasos numerados porque un diagrama que apila las ramas del
coordinador esconde el orden en que ocurren las cosas. Iconos, identificadores
y marcas de novedad salen del catálogo.
"""

from __future__ import annotations

from html import escape
from typing import Any

COORDINATOR = "job-search-coordinator"

# (agente o None si el paso es de la persona, título, descripción, resultado)
STEPS: list[tuple[str | None, str, tuple[str, str, str], str]] = [
    ("candidate-profile-agent", "Tu perfil", ("Pide tus datos una vez", "y explora las fuentes", "que autorices"), "perfil.md"),
    ("job-application-agent", "Postulaciones", ("Lee cada oferta,", "la evalúa y redacta", "el borrador"), "borradores"),
    ("independent-verification-agent", "Segunda lectura", ("Contrasta el borrador", "con tu perfil en un", "contexto aparte"), "observaciones"),
    (None, "Tú decides", ("Apruebas, inicias", "sesión, resuelves", "el CAPTCHA y envías"), "tu confirmación"),
    ("job-application-agent", "Reportes", ("Registra lo que", "confirmas y arma", "los tres reportes"), "postulación·portal·fecha"),
]

WIDTH = 900
MARGIN = 12
GAP = 20
CARD_WIDTH = (WIDTH - 2 * MARGIN - (len(STEPS) - 1) * GAP) // len(STEPS)
BAND_Y = 46
BAND_HEIGHT = 52
CARD_Y = BAND_Y + BAND_HEIGHT + 18
CARD_HEIGHT = 238
HEIGHT = CARD_Y + CARD_HEIGHT + 40

DESCRIPTION = (
    '<desc id="descripcion">Cinco pasos de izquierda a derecha: perfil, postulaciones, segunda lectura, '
    'decisión de la persona y reportes, coordinados por job-search-coordinator.</desc>'
)

STYLE = (
    "<style>"
    "text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;fill:#1f2328}"
    ".title{font-size:18px;font-weight:700}"
    ".step{font-size:14px;font-weight:700;text-anchor:middle}"
    ".body{font-size:12.5px;text-anchor:middle}"
    ".id{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace;font-size:10.5px;fill:#57606a}"
    ".center{text-anchor:middle}"
    ".out{font-size:11px;font-weight:600;text-anchor:middle;fill:#0969da}"
    ".number{font-size:13px;font-weight:700;text-anchor:middle;fill:#ffffff}"
    ".icon{font-size:24px;text-anchor:middle}"
    ".band{font-size:13.5px;font-weight:600}"
    ".new{font-size:9.5px;font-weight:700;letter-spacing:.3px;text-anchor:middle;fill:#ffffff}"
    ".foot{font-size:12.5px;text-anchor:middle;fill:#57606a}"
    "</style>"
)


def _text(x: int, y: int, content: str, css: str) -> str:
    return f'<text x="{x}" y="{y}" class="{css}">{escape(content)}</text>'


def _new_pill(center: int, y: int, added: str) -> list[str]:
    return [
        f'<rect x="{center - 61}" y="{y}" width="122" height="14" rx="7" fill="#1a7f37"/>',
        _text(center, y + 10, f"NUEVO · {added}", "new"),
    ]


def _id_lines(agent_id: str) -> list[str]:
    """Parte un identificador largo en dos líneas, cortando en un guion."""
    if len(agent_id) <= 23:
        return [agent_id]
    cut = agent_id.index("-", agent_id.index("-")) + 1
    return [agent_id[:cut], agent_id[cut:]]


def render_job_flow(catalog: dict[str, Any]) -> str:
    agents = {agent["id"]: agent for agent in catalog["agents"]}
    coordinator = agents[COORDINATOR]
    delegated = {
        name.strip()
        for tool in coordinator["tools"] if tool.startswith("Agent(")
        for name in tool[len("Agent("):-1].split(",")
    }
    drawn = {aid for aid, *_ in STEPS if aid}
    if delegated != drawn:
        raise ValueError(
            "El recorrido de búsqueda no coincide con los delegados del coordinador; edite job_flow.py. "
            f"Delegados: {sorted(delegated)}. Dibujados: {sorted(drawn)}."
        )

    parts = [
        "<!-- Generado por `operational-agents sync`. Edita job_flow.py o el catálogo, no este archivo. -->",
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" '
        'role="img" aria-labelledby="titulo descripcion">',
        '<title id="titulo">Cómo funciona la búsqueda de trabajo</title>',
        DESCRIPTION,
        STYLE,
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="12" fill="#f6f8fa" stroke="#d0d7de"/>',
        _text(MARGIN + 4, 29, "Cómo funciona, de izquierda a derecha", "title"),
        f'<rect x="{MARGIN}" y="{BAND_Y}" width="{WIDTH - 2 * MARGIN}" height="{BAND_HEIGHT}" rx="8" fill="#ffffff" stroke="#8250df"/>',
        _text(MARGIN + 30, BAND_Y + 35, coordinator["icon"], "icon"),
        _text(MARGIN + 58, BAND_Y + 23, "Coordina el recorrido y reúne tus decisiones en una sola cola", "band"),
        _text(MARGIN + 58, BAND_Y + 41, COORDINATOR, "id"),
    ]
    if "added" in coordinator:
        parts += _new_pill(WIDTH - MARGIN - 76, BAND_Y + 19, coordinator["added"])

    for index, (aid, title, description, output) in enumerate(STEPS):
        x = MARGIN + index * (CARD_WIDTH + GAP)
        center = x + CARD_WIDTH // 2
        color = "#8250df" if aid else "#9a6700"
        if aid:
            parts.append(f'<path d="M{center} {BAND_Y + BAND_HEIGHT}V{CARD_Y}" stroke="#8250df" stroke-dasharray="3 3"/>')
        parts.append(
            f'<rect x="{x}" y="{CARD_Y}" width="{CARD_WIDTH}" height="{CARD_HEIGHT}" rx="10" '
            f'fill="{"#ffffff" if aid else "#fff8c5"}" stroke="{color}" stroke-width="{1 if aid else 2}"/>'
        )
        parts.append(f'<circle cx="{x + 20}" cy="{CARD_Y + 20}" r="11" fill="{color}"/>')
        parts.append(_text(x + 20, CARD_Y + 25, str(index + 1), "number"))
        parts.append(_text(center, CARD_Y + 48, agents[aid]["icon"] if aid else "👤", "icon"))
        parts.append(_text(center, CARD_Y + 76, title, "step"))
        for line, content in enumerate(description):
            parts.append(_text(center, CARD_Y + 100 + line * 17, content, "body"))
        if aid:
            for line, content in enumerate(_id_lines(aid)):
                parts.append(_text(center, CARD_Y + 164 + line * 13, content, "id center"))
        parts.append(_text(center, CARD_Y + 204, f"→ {output}", "out"))
        if aid and "added" in agents[aid]:
            parts += _new_pill(center, CARD_Y + 214, agents[aid]["added"])
        if index < len(STEPS) - 1:
            tip = x + CARD_WIDTH + GAP - 2
            middle = CARD_Y + CARD_HEIGHT // 2
            parts.append(f'<path d="M{x + CARD_WIDTH + 2} {middle}H{tip - 6}" stroke="#57606a" stroke-width="2"/>')
            parts.append(f'<path d="M{tip - 8} {middle - 6}L{tip} {middle}L{tip - 8} {middle + 6}Z" fill="#57606a"/>')

    parts.append(_text(WIDTH // 2, HEIGHT - 16, "Tus claves nunca pasan por un agente · todo se guarda en tu carpeta privada", "foot"))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
