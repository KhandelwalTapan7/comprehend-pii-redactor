# Redaction Desk

A PII scanner and redactor built on **Amazon Comprehend**'s
`DetectPiiEntities` API, with a Streamlit UI.

## Project structure

```
redaction_desk/
├── app.py                     # entry point — run this with streamlit
├── config.py                  # constants, PII labels, design tokens
├── styles.py                  # CSS injection
├── state.py                   # session_state helpers
├── aws_client.py               # boto3 Comprehend client (cached)
├── pii_engine.py                # the actual Comprehend call + filtering
├── redaction.py                  # highlight/redact rendering + plaintext export
├── components/
│   ├── header.py                  # title banner + "Confidential" stamp
│   ├── sidebar.py                   # confidence slider, view toggle, stats
│   ├── stats.py                       # stat cards (chars scanned, entities found)
│   ├── input_panel.py                  # text input, scan button, findings, download
│   └── document_view.py                 # the rendered "paper" document card
├── requirements.txt
└── README.md
```

## Setup

1. **IAM permissions** — attach a policy allowing at least:
   `comprehend:DetectPiiEntities` (see `comprehend-iam-policy.json`
   from the earlier step, or attach the AWS-managed `ComprehendFullAccess`
   policy).

2. **AWS credentials** — configure locally with:
   ```bash
   aws configure
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run**:
   ```bash
   streamlit run app.py
   ```

## How it works

1. You paste text or upload a `.txt` file in the left panel.
2. Clicking **Scan for PII** calls `pii_engine.scan_for_pii()`, which
   invokes `comprehend.detect_pii_entities()` and filters results by
   your chosen confidence threshold.
3. `redaction.render_document()` turns the raw text + entity offsets
   into HTML — either yellow-highlighted (Reveal mode) or blacked out
   with redaction bars (Redact mode).
4. `redaction.build_redacted_plaintext()` produces a clean, downloadable
   `.txt` version with `[TYPE REDACTED]` placeholders.

## Notes / limits

- Comprehend's `DetectPiiEntities` call caps input at **100,000 bytes**
  per request — the app blocks the Scan button if you exceed this.
- PII detection is most reliable for **English** text.
- The redaction bars in "Redact" mode are length-matched to the
  original PII span (e.g. a 16-character card number becomes 16 `█`
  characters). This is common in redaction UIs but can itself leak
  information about the redacted value's length. For stricter privacy,
  swap the bar for a fixed-width placeholder like `[REDACTED]` in
  `redaction.py`.
