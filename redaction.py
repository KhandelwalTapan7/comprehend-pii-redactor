"""
redaction.py — turns (text, entities) into either:
  1. HTML for on-screen display (highlighted or redacted spans), or
  2. plain text for download (with [TYPE REDACTED] placeholders).

Kept separate from pii_engine.py because this is purely a rendering
concern — it has no AWS dependency at all.
"""

import html

from config import PII_TYPE_LABELS


def render_document(text: str, entities: list, mode: str) -> str:
    """
    Build an HTML-escaped version of `text` with PII spans wrapped in a
    highlight (mode == 'reveal') or a redaction bar (mode == 'redact').

    Overlapping entities (shouldn't normally happen, but Comprehend can
    occasionally return them) are skipped rather than double-wrapped.
    """
    if not entities:
        return html.escape(text)

    parts = []
    cursor = 0
    for e in entities:
        start, end = e["BeginOffset"], e["EndOffset"]
        if start < cursor:
            continue  # overlapping entity, skip
        parts.append(html.escape(text[cursor:start]))
        span_text = text[start:end]

        if mode == "redact":
            bar = "█" * max(3, len(span_text))
            parts.append(f'<span class="pii-redact">{bar}</span>')
        else:
            label = PII_TYPE_LABELS.get(e["Type"], e["Type"])
            parts.append(
                f'<span class="pii-hilite" title="{label} · {e["Score"]:.0%}">'
                f'{html.escape(span_text)}</span>'
            )
        cursor = end

    parts.append(html.escape(text[cursor:]))
    return "".join(parts)


def build_redacted_plaintext(text: str, entities: list) -> str:
    """Produce a plain-text redacted version for download (no HTML)."""
    if not entities:
        return text

    out = []
    cursor = 0
    for e in entities:
        start, end = e["BeginOffset"], e["EndOffset"]
        if start < cursor:
            continue
        out.append(text[cursor:start])
        label = PII_TYPE_LABELS.get(e["Type"], e["Type"])
        out.append(f"[{label.upper()} REDACTED]")
        cursor = end

    out.append(text[cursor:])
    return "".join(out)
