import unittest

import exercises


class CountWordsTest(unittest.TestCase):
    def test_counts_are_case_insensitive(self):
        self.assertEqual(exercises.count_words("The the THE"), {"the": 3})

    def test_punctuation_is_stripped_from_the_ends(self):
        self.assertEqual(exercises.count_words("cat, cat!"), {"cat": 2})

    def test_empty_text_gives_an_empty_dict(self):
        self.assertEqual(exercises.count_words("   "), {})


class TopNTest(unittest.TestCase):
    def test_highest_first(self):
        self.assertEqual(exercises.top_n({"a": 1, "b": 3}, 2), [("b", 3), ("a", 1)])

    def test_ties_break_by_name(self):
        self.assertEqual(exercises.top_n({"b": 5, "a": 5}, 2), [("a", 5), ("b", 5)])

    def test_n_larger_than_the_input_returns_everything(self):
        self.assertEqual(len(exercises.top_n({"a": 1}, 10)), 1)


class ParseIntsTest(unittest.TestCase):
    def test_keeps_integers_and_counts_the_rest(self):
        numbers, dropped = exercises.parse_ints(["1", "x", None, "3.5", "2"])
        self.assertEqual(numbers, [1, 2])
        self.assertEqual(dropped, 3)

    def test_all_bad_input_is_not_an_exception(self):
        self.assertEqual(exercises.parse_ints(["x"]), ([], 1))


class EvensSquaredTest(unittest.TestCase):
    def test_only_evens_and_in_order(self):
        self.assertEqual(exercises.evens_squared([3, 4, 5, 6]), [16, 36])

    def test_no_evens_is_an_empty_list(self):
        self.assertEqual(exercises.evens_squared([1, 3]), [])


class FormatTableTest(unittest.TestCase):
    def test_header_rule_matches_the_column_width(self):
        table = exercises.format_table([("Aya", 92)])
        header, rule, _ = table.split("\n")
        self.assertEqual(len(rule.split("  ")[0]), len("name"))
        self.assertTrue(header.startswith("name"))

    def test_wide_cell_sets_the_width(self):
        table = exercises.format_table([("Bassem", 74)])
        self.assertEqual(len(table.split("\n")[1].split("  ")[0]), len("Bassem"))


class MergeTotalsTest(unittest.TestCase):
    def test_shared_keys_are_summed(self):
        self.assertEqual(exercises.merge_totals({"a": 1, "b": 2}, {"b": 3, "c": 4}),
                         {"a": 1, "b": 5, "c": 4})

    def test_inputs_are_not_modified(self):
        first = {"a": 1}
        exercises.merge_totals(first, {"a": 2})
        self.assertEqual(first, {"a": 1})


if __name__ == "__main__":
    unittest.main()
