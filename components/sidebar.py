"""
components/sidebar.py — the settings rail: confidence threshold,
reveal/redact toggle, session stats, and runtime info.
"""

import streamlit as st

from config import REGION


def render_sidebar() -> tuple[float, str]:
    """
    Render the sidebar and return (min_score, mode_key) where
    mode_key is either "reveal" or "redact".
    """
    with st.sidebar:
        st.markdown('<div class="side-label">Detection</div>', unsafe_allow_html=True)
        min_score = st.slider("Minimum confidence", 0.0, 1.0, 0.5, 0.05)
        st.caption("Entities scoring below this are ignored.")

        st.markdown('<div class="side-label">View</div>', unsafe_allow_html=True)
        view_mode = st.radio(
            "Document view", ["Reveal (highlight)", "Redact (mask)"], index=1
        )

        st.markdown('<div class="side-label">Session</div>', unsafe_allow_html=True)
        st.metric("Scans this session", st.session_state.scan_count)

        st.markdown('<div class="side-label">Runtime</div>', unsafe_allow_html=True)
        st.caption(f"Region: {REGION}")
        st.caption("Backend: Amazon Comprehend · DetectPiiEntities")

    mode_key = "redact" if view_mode.startswith("Redact") else "reveal"
    return min_score, mode_key
