"""larzcsv - friendly CSV: parse to dicts, catch ragged rows, summarize columns. Zero deps."""
from larzcsv.friendly import parse, to_csv, columns, column, summarize, CsvError
__version__ = "0.1.0"
__all__ = ["parse", "to_csv", "columns", "column", "summarize", "CsvError"]
