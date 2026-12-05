import unittest

from csvdedupe import dedupe, resolve_keys


class TestCsvdedupe(unittest.TestCase):
    def test_whole_row_duplicates(self):
        rows = [["a", "b"], ["1", "x"], ["1", "x"], ["2", "x"]]
        kept, removed = dedupe(rows)
        self.assertEqual(kept, [["a", "b"], ["1", "x"], ["2", "x"]])
        self.assertEqual(removed, 1)

    def test_trims_spaces_when_comparing(self):
        rows = [["a"], [" Ann "], ["Ann"]]
        kept, removed = dedupe(rows)
        self.assertEqual(len(kept), 2)
        self.assertEqual(removed, 1)

    def test_key_by_name_keeps_first(self):
        rows = [["id", "email", "note"], ["1", "a@x", "first"], ["2", "a@x", "second"], ["3", "b@x", "third"]]
        kept, removed = dedupe(rows, ["email"])
        self.assertEqual(kept[1], ["1", "a@x", "first"])
        self.assertEqual(len(kept), 3)
        self.assertEqual(removed, 1)

    def test_key_by_number(self):
        self.assertEqual(resolve_keys(["a", "b", "c"], ["2"]), [1])

    def test_unknown_column_raises(self):
        with self.assertRaises(ValueError):
            resolve_keys(["a"], ["nope"])

    def test_short_rows_with_key(self):
        rows = [["a", "b"], ["1"], ["1", ""]]
        kept, removed = dedupe(rows, ["b"])
        self.assertEqual(removed, 1)

    def test_empty_file(self):
        self.assertEqual(dedupe([]), ([], 0))

    def test_header_only(self):
        self.assertEqual(dedupe([["a", "b"]]), ([["a", "b"]], 0))


if __name__ == "__main__":
    unittest.main()
