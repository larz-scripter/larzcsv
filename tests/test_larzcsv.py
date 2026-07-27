"""larzcsv test suite - pure stdlib unittest, zero dependencies."""
import unittest
from larzcsv import parse, to_csv, columns, column, summarize, CsvError


class TestParse(unittest.TestCase):
    def test_dicts(self):
        rows = parse("name,score\nAda,90\nBob,75")
        self.assertEqual(rows[0], {"name": "Ada", "score": "90"})
        self.assertEqual(len(rows), 2)

    def test_quoted_field_with_comma(self):
        rows = parse('name,note\n"Ada, A.",hi')
        self.assertEqual(rows[0]["name"], "Ada, A.")

    def test_ragged_row_errors(self):
        try:
            parse("a,b\n1,2,3")
            self.fail("should have raised")
        except CsvError as e:
            self.assertIn("row 2", str(e))

    def test_no_headers(self):
        self.assertEqual(parse("1,2\n3,4", headers=False), [["1", "2"], ["3", "4"]])

    def test_empty(self):
        self.assertEqual(parse(""), [])


class TestRoundTripColumns(unittest.TestCase):
    def test_to_csv_roundtrip(self):
        rows = parse("name,score\nAda,90")
        text = to_csv(rows)
        self.assertEqual(parse(text), rows)

    def test_columns_and_column(self):
        rows = parse("name,score\nAda,90\nBob,75")
        self.assertEqual(columns(rows), ["name", "score"])
        self.assertEqual(column(rows, "name"), ["Ada", "Bob"])


class TestSummarize(unittest.TestCase):
    def test_summary(self):
        rows = parse("name,score\nAda,90\nBob,70")
        s = summarize(rows)
        self.assertIn("2 rows, 2 columns", s)
        self.assertIn("name (text: 2 unique)", s)
        self.assertIn("score (numeric: min 70, max 90, avg 80)", s)

    def test_empty(self):
        self.assertIn("empty", summarize([]))


if __name__ == "__main__":
    unittest.main()
