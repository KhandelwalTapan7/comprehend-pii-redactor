"""
pii_engine.py — the actual AWS Comprehend call and entity post-processing.

This module knows nothing about Streamlit or UI; it just takes text in
and returns a clean, sorted, filtered list of PII entities out. Keeping
it UI-agnostic makes it independently testable and reusable (e.g. in a
CLI script or a batch job) without dragging Streamlit along.
"""

from config import LANGUAGE_CODE


def scan_for_pii(client, text: str, min_score: float = 0.5) -> list:
    """
    Call Comprehend's DetectPiiEntities and return entities that meet
    the minimum confidence score, sorted by their position in the text.

    Args:
        client: a boto3 Comprehend client (see aws_client.get_comprehend_client)
        text: the text to scan (must be <= 100,000 bytes UTF-8)
        min_score: entities scoring below this confidence are dropped

    Returns:
        List of entity dicts, each with at least:
        {"Type": str, "Score": float, "BeginOffset": int, "EndOffset": int}
    """
    response = client.detect_pii_entities(Text=text, LanguageCode=LANGUAGE_CODE)
    entities = response.get("Entities", [])
    entities = [e for e in entities if e["Score"] >= min_score]
    entities.sort(key=lambda e: e["BeginOffset"])
    return entities


def summarize_entity_counts(entities: list, type_labels: dict) -> dict:
    """
    Turn a list of entities into a {friendly_label: count} dict,
    used to populate the findings table in the UI.
    """
    counts = {}
    for e in entities:
        label = type_labels.get(e["Type"], e["Type"])
        counts[label] = counts.get(label, 0) + 1
    return counts


def text_exceeds_limit(text: str, max_bytes: int) -> tuple[bool, int]:
    """Return (exceeds, byte_length) for the given text against max_bytes."""
    byte_len = len(text.encode("utf-8"))
    return byte_len > max_bytes, byte_len
