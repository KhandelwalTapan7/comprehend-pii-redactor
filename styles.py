"""
styles.py — a single function that injects all custom CSS. Isolating
this here means the visual design can be reworked without touching any
application logic in the other modules.
"""

import streamlit as st

from config import (
    DESK_BG, DESK_PANEL, PAPER, PAPER_LINE,
    INK, INK_SOFT, STAMP_RED, HILITE, REDACT_BLK,
)


def inject_css():
    st.markdown(
        f"""
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link href="https://fonts.googleapis.com/css2?family=Special+Elite&family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">

        <style>
        :root {{
            --desk-bg: {DESK_BG};
            --desk-panel: {DESK_PANEL};
            --paper: {PAPER};
            --paper-line: {PAPER_LINE};
            --ink: {INK};
            --ink-soft: {INK_SOFT};
            --stamp-red: {STAMP_RED};
            --hilite: {HILITE};
            --redact-blk: {REDACT_BLK};
        }}

        html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}

        .stApp {{
            background: radial-gradient(circle at 50% -10%, #1D1B19 0%, {DESK_BG} 60%);
            color: #EDE7D8;
        }}

        section[data-testid="stSidebar"] {{
            background: {DESK_PANEL};
            border-right: 1px solid #2B2825;
        }}
        section[data-testid="stSidebar"] * {{ color: #EDE7D8 !important; }}

        header[data-testid="stHeader"] {{ background: transparent; }}
        #MainMenu, footer {{ visibility: hidden; }}

        ::-webkit-scrollbar {{ width: 8px; }}
        ::-webkit-scrollbar-thumb {{ background: #3A3631; border-radius: 4px; }}

        .desk-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 16px;
            border-bottom: 1px solid #2B2825;
            margin-bottom: 22px;
        }}

        .desk-title {{
            font-family: 'Oswald', sans-serif;
            font-weight: 700;
            font-size: 2rem;
            letter-spacing: 0.02em;
            text-transform: uppercase;
            color: #EDE7D8;
            margin: 0;
        }}

        .desk-subtitle {{
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            color: #9B9284;
            margin-top: 2px;
        }}

        .stamp {{
            font-family: 'Oswald', sans-serif;
            font-weight: 700;
            font-size: 0.85rem;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: var(--stamp-red);
            border: 3px solid var(--stamp-red);
            border-radius: 4px;
            padding: 6px 16px;
            transform: rotate(-4deg);
            opacity: 0.85;
            display: inline-block;
        }}

        .stat-row {{ display: flex; gap: 10px; margin-bottom: 22px; flex-wrap: wrap; }}
        .stat-card {{
            flex: 1; min-width: 140px;
            background: {DESK_PANEL};
            border: 1px solid #2B2825;
            border-radius: 8px;
            padding: 12px 16px;
        }}
        .stat-label {{
            font-family: 'Inter', sans-serif;
            font-size: 0.68rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #8B8375;
        }}
        .stat-value {{
            font-family: 'Oswald', sans-serif;
            font-size: 1.6rem;
            color: #EDE7D8;
            margin-top: 2px;
        }}

        .doc-card {{
            background: var(--paper);
            color: var(--ink);
            border-radius: 4px;
            padding: 34px 38px;
            box-shadow: 0 12px 30px rgba(0,0,0,0.45);
            background-image:
                repeating-linear-gradient(
                    180deg,
                    transparent 0px,
                    transparent 27px,
                    var(--paper-line) 28px
                );
            font-family: 'Special Elite', monospace;
            font-size: 1.02rem;
            line-height: 28px;
            white-space: pre-wrap;
            position: relative;
        }}

        .doc-card::before {{
            content: "";
            position: absolute;
            top: 14px; right: 18px;
            width: 10px; height: 10px;
            border-radius: 50%;
            background: #C9C1A6;
            box-shadow: -22px 0 0 #C9C1A6;
        }}

        .pii-hilite {{
            background: var(--hilite);
            padding: 1px 2px;
            border-radius: 2px;
            box-shadow: 0 0 0 1px rgba(0,0,0,0.15);
        }}

        .pii-redact {{
            background: var(--redact-blk);
            color: var(--redact-blk);
            padding: 1px 4px;
            border-radius: 1px;
            user-select: none;
        }}

        .empty-desk {{
            text-align: center;
            padding: 70px 20px;
            border: 1px dashed #3A3631;
            border-radius: 10px;
            color: #8B8375;
        }}
        .empty-desk .big {{
            font-family: 'Oswald', sans-serif;
            font-size: 1.1rem;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            color: #C9C1A6;
            margin-bottom: 8px;
        }}

        .side-label {{
            font-family: 'Oswald', sans-serif;
            font-size: 0.72rem;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #8B8375;
            margin: 16px 0 6px 0;
            border-bottom: 1px solid #2B2825;
            padding-bottom: 5px;
        }}

        .stButton > button {{
            background: transparent;
            border: 1px solid var(--stamp-red);
            color: var(--stamp-red);
            border-radius: 4px;
            font-family: 'Oswald', sans-serif;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            font-size: 0.78rem;
        }}
        .stButton > button:hover {{
            background: var(--stamp-red);
            color: #111010;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
