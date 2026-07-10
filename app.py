"""
Redaction Desk — a PII scanner & redactor built on Amazon Comprehend.

This file is intentionally thin: it just wires together the modules
below into a page. All the real logic lives in:

    config.py               constants, PII labels, design tokens
    styles.py               CSS injection
    state.py                session_state helpers
    aws_client.py           boto3 Comprehend client
    pii_engine.py           the DetectPiiEntities call + filtering
    redaction.py            highlight/redact rendering + plaintext export
    components/header.py    title banner + stamp
    components/sidebar.py   settings rail
    components/stats.py     stat cards
    components/input_panel.py   text input, scan button, findings, download
    components/document_view.py the rendered document card

Run with:
    streamlit run app.py
"""

import streamlit as st

from aws_client import get_comprehend_client
from components.document_view import render_document_view
from components.header import render_header
from components.input_panel import render_input_panel
from components.sidebar import render_sidebar
from state import init_state
from styles import inject_css


def main():
    st.set_page_config(
        page_title="Redaction Desk",
        page_icon="■",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    inject_css()
    init_state()

    min_score, mode_key = render_sidebar()
    render_header()

    input_col, doc_col = st.columns([1, 2], gap="large")

    with input_col:
        client = get_comprehend_client()
        render_input_panel(client, min_score)

    with doc_col:
        render_document_view(mode_key)


if __name__ == "__main__":
    main()
