"""
components/header.py — the top banner: title, subtitle, and the
rotated "Confidential" stamp.
"""

import streamlit as st


def render_header():
    st.markdown(
        """
        <div class="desk-header">
            <div>
                <div class="desk-title">■ Redaction Desk</div>
                <div class="desk-subtitle">PII scanner &amp; redactor · powered by Amazon Comprehend</div>
            </div>
            <div class="stamp">Confidential</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
