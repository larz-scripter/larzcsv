# larzcsv

**Friendly CSV — parse to dicts, catch ragged rows, summarise the columns.**

The companion to [larzjson](https://github.com/larz-scripter/larzjson) for the
other everyday data format. larzcsv wraps the standard library's robust CSV
parsing (so quoting and commas-in-fields just work) and adds the beginner-friendly
layer: rows as dictionaries keyed by header, a clear error when a row has the
wrong number of fields, and a plain-English summary of the columns. Zero
third-party dependencies.

## Install

```bash
pip install larzcsv
```

## Use

```python
from larzcsv import parse, to_csv, columns, summarize

rows = parse("name,score\nAda,90\nBob,75")
rows[0]                         # {'name': 'Ada', 'score': '90'}
columns(rows)                   # ['name', 'score']
print(summarize(rows))          # 2 rows, 2 columns: name (text...), score (numeric...)
to_csv(rows)                    # back to CSV text
```

## Learn to code with Larz

Part of the **learn-to-code toolkit** in the [Larz stack](https://github.com/larz-scripter) —
see the [Learn to Code platform](https://larzos.com/learn/).

## Tests

```bash
python -m unittest discover -s tests -v   # 9 tests
```

## License

MIT (c) larz-scripter
