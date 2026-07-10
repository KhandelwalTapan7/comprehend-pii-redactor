"""
state.py — centralizes Streamlit session_state initialization so every
module reads/writes the same keys without repeating the "if not in
session_state" boilerplate everywhere.
"""

import streamlit as st


def init_state():
    """Ensure all session_state keys exist with sensible defaults."""
    defaults = {
        "last_text": "",
        "last_entities": [],
        "scan_count": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def record_scan(text: str, entities: list):
    """Store the results of a scan and bump the scan counter."""
    st.session_state.last_text = text
    st.session_state.last_entities = entities
    st.session_state.scan_count += 1
