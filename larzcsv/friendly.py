# -*- coding: utf-8 -*-
"""Friendly CSV - parse to dicts, catch ragged rows, summarize the columns.

The companion to larzjson for the other everyday data format. larzcsv wraps the
standard library's robust CSV parsing (so quoting and commas-in-fields just work)
and adds the beginner-friendly layer on top: rows as dictionaries keyed by header,
a clear error when a row has the wrong number of fields, and a plain-English
summary of the columns. Zero third-party dependencies.

    from larzcsv import parse, to_csv, columns, summarize

    rows = parse("name,score\\nAda,90\\nBob,75")
    rows[0]                         # {'name': 'Ada', 'score': '90'}
    columns(rows)                   # ['name', 'score']
    print(summarize(rows))          # 2 rows, 2 columns: name (text...), score (numeric...)
    to_csv(rows)                    # back to CSV text
"""

import csv as _csv
import io

__all__ = ["parse", "to_csv", "columns", "column", "summarize", "CsvError"]


class CsvError(ValueError):
    """A malformed CSV (e.g. a row with the wrong number of fields)."""


def parse(text, headers=True):
    """Parse CSV text. With ``headers`` (default), return a list of dicts keyed by
    the first row; otherwise a list of lists. Raises CsvError on ragged rows."""
    rows = list(_csv.reader(io.StringIO(text)))
    if not rows:
        return []
    if not headers:
        return rows
    head = rows[0]
    out = []
    for i, r in enumerate(rows[1:], start=2):
        if len(r) != len(head):
            raise CsvError("row %d has %d field%s, but the header has %d"
                           % (i, len(r), "" if len(r) == 1 else "s", len(head)))
        out.append(dict(zip(head, r)))
    return out


def to_csv(rows, headers=None):
    """Turn a list of dicts (or list of lists) back into CSV text."""
    buf = io.StringIO()
    writer = _csv.writer(buf)
    if rows and isinstance(rows[0], dict):
        head = headers or list(rows[0].keys())
        writer.writerow(head)
        for r in rows:
            writer.writerow([r.get(h, "") for h in head])
    else:
        if headers:
            writer.writerow(headers)
        for r in rows:
            writer.writerow(list(r))
    return buf.getvalue()


def columns(rows):
    """The column names, if ``rows`` is a list of dicts (else an empty list)."""
    return list(rows[0].keys()) if rows and isinstance(rows[0], dict) else []


def column(rows, name):
    """All values in one column (list of dicts)."""
    return [r.get(name) for r in rows]


def _numbers(values):
    nums = []
    for v in values:
        try:
            nums.append(float(v))
        except (ValueError, TypeError):
            return None
    return nums


def summarize(rows):
    """A plain-English summary: row/column counts and per-column type + stats."""
    if not rows:
        return "empty (0 rows)"
    cols = columns(rows)
    if not cols:
        return "%d rows (no header)" % len(rows)
    parts = []
    for c in cols:
        values = [r.get(c) for r in rows]
        nums = _numbers(values)
        if nums:
            parts.append("%s (numeric: min %g, max %g, avg %g)"
                         % (c, min(nums), max(nums), sum(nums) / len(nums)))
        else:
            parts.append("%s (text: %d unique)" % (c, len(set(values))))
    return ("%d rows, %d columns:\n" % (len(rows), len(cols))
            + "\n".join("  " + p for p in parts))
