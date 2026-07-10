"""
components/document_view.py — the right column: the stat rail plus
either an empty state or the rendered "paper" document card.
"""

import streamlit as st

from components.stats import render_stat_row
from redaction import render_document


def render_document_view(mode_key: str):
    text = st.session_state.last_text
    entities = st.session_state.last_entities

    render_stat_row(
        char_count=len(text),
        total_entities=len(entities),
        mode_key=mode_key,
    )

    if not text:
        st.markdown(
            """
            <div class="empty-desk">
                <div class="big">No document loaded</div>
                Paste or upload text on the left, then scan it.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    rendered = render_document(text, entities, mode_key)
    st.markdown(f'<div class="doc-card">{rendered}</div>', unsafe_allow_html=True)
