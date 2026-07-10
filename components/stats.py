"""
components/stats.py — the three-card stat rail (characters scanned,
entities found, current view mode).
"""

import streamlit as st


def render_stat_row(char_count: int, total_entities: int, mode_key: str):
    st.markdown(
        f"""
        <div class="stat-row">
            <div class="stat-card">
                <div class="stat-label">Characters scanned</div>
                <div class="stat-value">{char_count:,}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">PII entities found</div>
                <div class="stat-value">{total_entities}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">View mode</div>
                <div class="stat-value">{"Redacted" if mode_key == "redact" else "Revealed"}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
