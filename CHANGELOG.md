# Changelog

## 0.1.0
First release. Pure Python, wraps stdlib csv, zero third-party dependencies.
- parse(text): rows as dicts keyed by header; a clear error on ragged rows.
- to_csv(rows): dicts (or lists) back to CSV text.
- columns / column / summarize (per-column type + numeric stats).
- 9 tests.
