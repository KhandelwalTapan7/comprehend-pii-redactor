"""
config.py — all constants live here: AWS settings, PII type labels,
and the design token palette used by styles.py.
"""

# ============================================================================
# AWS / COMPREHEND SETTINGS
# ============================================================================

REGION = "us-east-1"
LANGUAGE_CODE = "en"           # Comprehend PII detection is reliable in English
MAX_BYTES = 100_000              # Comprehend's per-call limit for DetectPiiEntities

# ============================================================================
# PII TYPE LABELS
# ----------------------------------------------------------------------------
# Amazon Comprehend returns entity types as upper-snake-case codes
# (e.g. "CREDIT_DEBIT_NUMBER"). This maps them to friendly display labels.
# ============================================================================

PII_TYPE_LABELS = {
    "NAME": "Name",
    "EMAIL": "Email",
    "PHONE": "Phone",
    "ADDRESS": "Address",
    "SSN": "SSN",
    "CREDIT_DEBIT_NUMBER": "Card number",
    "CREDIT_DEBIT_CVV": "Card CVV",
    "CREDIT_DEBIT_EXPIRY": "Card expiry",
    "BANK_ACCOUNT_NUMBER": "Bank account",
    "BANK_ROUTING": "Bank routing",
    "DATE_TIME": "Date/time",
    "AGE": "Age",
    "USERNAME": "Username",
    "PASSWORD": "Password",
    "IP_ADDRESS": "IP address",
    "MAC_ADDRESS": "MAC address",
    "URL": "URL",
    "AWS_ACCESS_KEY": "AWS access key",
    "AWS_SECRET_KEY": "AWS secret key",
    "PIN": "PIN",
    "PASSPORT_NUMBER": "Passport number",
    "DRIVER_ID": "Driver's license",
}

# ============================================================================
# DESIGN TOKENS
# ----------------------------------------------------------------------------
# Palette : a dark review-desk chrome (near-black) surrounding a cream
#           "paper" document card — like a scanned classified file under
#           a desk lamp. Stamp red marks flagged PII; redaction bars are
#           true black.
# Type    : "Special Elite" (typewriter) for the document body, "Oswald"
#           (condensed caps) for stamps/headers, "Inter" for UI chrome.
# ============================================================================

DESK_BG = "#111010"
DESK_PANEL = "#1B1918"
PAPER = "#F3EEDF"
PAPER_LINE = "#D9D2BC"
INK = "#1C1A16"
INK_SOFT = "#6B655A"
STAMP_RED = "#B23A2E"
HILITE = "#F2CB4E"
REDACT_BLK = "#0B0B0B"
