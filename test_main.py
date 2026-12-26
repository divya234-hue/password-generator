"""Automated tests for main.py. Run with: python -m unittest -v"""

import io
import string
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


def run_program(*answers):
    """Run the program with typed answers and return everything it printed."""
    screen = io.StringIO()
    with patch("builtins.input", side_effect=answers), redirect_stdout(screen):
        main.main()
    return screen.getvalue()


class TestLength(unittest.TestCase):
    def test_accepts_minimum_length(self):
        self.assertEqual(main.check_length("8"), 8)

    def test_accepts_maximum_length(self):
        self.assertEqual(main.check_length("128"), 128)

    def test_ignores_surrounding_spaces(self):
        self.assertEqual(main.check_length(" 12 "), 12)

    def test_rejects_too_short(self):
        for text in ("7", "0", "-5"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "at least 8"):
                    main.check_length(text)

    def test_rejects_too_long(self):
        with self.assertRaisesRegex(ValueError, "at most 128"):
            main.check_length("129")

    def test_rejects_non_whole_numbers(self):
        for text in ("abc", "", "8.5"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "whole number"):
                    main.check_length(text)


class TestSelection(unittest.TestCase):
    def test_accepts_two_types(self):
        self.assertEqual(main.check_selection("1,3"), ["1", "3"])

    def test_accepts_spaces_between_numbers(self):
        self.assertEqual(main.check_selection("1, 2 4"), ["1", "2", "4"])

    def test_rejects_only_one_type(self):
        with self.assertRaisesRegex(ValueError, "at least 2"):
            main.check_selection("1")

    def test_repeated_type_counts_once(self):
        with self.assertRaisesRegex(ValueError, "at least 2"):
            main.check_selection("1,1")

    def test_rejects_empty_selection(self):
        with self.assertRaisesRegex(ValueError, "at least 2"):
            main.check_selection("")

    def test_rejects_unknown_option(self):
        for text in ("1,5", "1,x"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, "not a valid option"):
                    main.check_selection(text)


class TestGeneratePassword(unittest.TestCase):
    GROUPS = {
        "1": string.ascii_uppercase,
        "2": string.ascii_lowercase,
        "3": string.digits,
        "4": string.punctuation,
    }
    COMBINATIONS = ["12", "13", "14", "23", "24", "34",
                    "123", "124", "134", "234", "1234"]

    def test_every_combination_follows_the_rules(self):
        for combination in self.COMBINATIONS:
            allowed = "".join(self.GROUPS[key] for key in combination)
            with self.subTest(types=combination):
                # Repeat many times because the result is random.
                for _ in range(300):
                    password = main.generate_password(8, list(combination))
                    self.assertEqual(len(password), 8)
                    self.assertTrue(set(password) <= set(allowed))
                    for key in combination:
                        self.assertTrue(set(password) & set(self.GROUPS[key]))

    def test_required_characters_are_shuffled(self):
        # Without shuffling, the first character would always be uppercase.
        starts = {main.generate_password(8, ["1", "3"])[0].isdigit()
                  for _ in range(200)}
        self.assertEqual(starts, {True, False})


class TestProgram(unittest.TestCase):
    def test_displays_password(self):
        with patch("main.generate_password", return_value="Demo1234"):
            self.assertIn("Demo1234", run_program("8", "1,2,3", "n"))

    def test_asks_again_after_bad_length(self):
        output = run_program("5", "abc", "8", "1,2", "n")
        self.assertIn("at least 8", output)
        self.assertIn("whole number", output)
        self.assertEqual(output.count("Your password:"), 1)

    def test_asks_again_after_bad_selection(self):
        output = run_program("8", "1", "1,9", "1,2", "n")
        self.assertIn("at least 2", output)
        self.assertIn("not a valid option", output)
        self.assertEqual(output.count("Your password:"), 1)

    def test_generates_another_password(self):
        output = run_program("8", "1,2", "y", "10", "3,4", "n")
        self.assertEqual(output.count("Your password:"), 2)

    def test_asks_again_after_bad_yes_no_answer(self):
        output = run_program("8", "1,2", "maybe", "n")
        self.assertIn("Please enter y or n", output)
        self.assertEqual(output.count("Your password:"), 1)

    def test_ctrl_c_exits_politely(self):
        self.assertIn("Goodbye", run_program(KeyboardInterrupt))


if __name__ == "__main__":
    unittest.main()
