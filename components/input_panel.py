"""
components/input_panel.py — the left column: where text goes in,
the scan is triggered, and results (findings table + download) come
back out.
"""

from datetime import datetime

import streamlit as st

from config import MAX_BYTES, PII_TYPE_LABELS
from pii_engine import scan_for_pii, summarize_entity_counts, text_exceeds_limit
from redaction import build_redacted_plaintext
from state import record_scan


def render_input_panel(comprehend_client, min_score: float):
    st.markdown(
        '<div class="side-label" style="margin-top:0;">Source text</div>',
        unsafe_allow_html=True,
    )

    uploaded = st.file_uploader("Upload a .txt file", type=["txt"])
    default_text = uploaded.read().decode("utf-8", errors="ignore") if uploaded else ""

    text_input = st.text_area(
        "Paste text",
        value=default_text,
        height=280,
        placeholder="Paste a document, email, or transcript to scan for PII…",
        label_visibility="collapsed",
    )

    exceeds, byte_len = text_exceeds_limit(text_input, MAX_BYTES)
    if exceeds:
        st.error(
            f"Text is {byte_len:,} bytes — Comprehend's limit is {MAX_BYTES:,} bytes "
            f"per call. Trim the input or split it into smaller chunks."
        )

    scan_clicked = st.button(
        "Scan for PII",
        use_container_width=True,
        disabled=byte_len == 0 or exceeds,
    )

    if scan_clicked:
        with st.spinner("Comprehend is reviewing the document…"):
            try:
                entities = scan_for_pii(comprehend_client, text_input, min_score)
                record_scan(text_input, entities)
            except Exception as e:
                st.error(f"Scan failed: {e}")

    _render_findings_and_download()


def _render_findings_and_download():
    entities = st.session_state.last_entities
    if not entities:
        return

    st.markdown('<div class="side-label">Findings</div>', unsafe_allow_html=True)
    counts = summarize_entity_counts(entities, PII_TYPE_LABELS)
    table_rows = [{"Type": label, "Count": count} for label, count in sorted(counts.items())]
    st.dataframe(table_rows, use_container_width=True, hide_index=True)

    redacted_plain = build_redacted_plaintext(st.session_state.last_text, entities)
    st.download_button(
        "Download redacted .txt",
        data=redacted_plain,
        file_name=f"redacted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain",
        use_container_width=True,
    )
