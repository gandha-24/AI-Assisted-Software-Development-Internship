"""Unit tests for calculate_average in marks_calculator.py."""

import unittest

from marks_calculator import calculate_average


class TestCalculateAverageAIGenerated(unittest.TestCase):
    """Initial unit tests generated with AI assistance and reviewed."""

    def test_normal_positive_marks(self) -> None:
        self.assertEqual(calculate_average([80, 90, 100]), 90.0)

    def test_single_mark(self) -> None:
        self.assertEqual(calculate_average([75]), 75.0)

    def test_decimal_values(self) -> None:
        self.assertAlmostEqual(
            calculate_average([85.5, 90.25, 74.25]),
            83.3333333,
            places=6,
        )

    def test_zero_values(self) -> None:
        self.assertEqual(calculate_average([0, 0, 0]), 0.0)

    def test_negative_numeric_values(self) -> None:
        self.assertEqual(calculate_average([-10, -20, 0]), -10.0)

    def test_empty_list_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_invalid_string_element_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_average([80, "90"])  # type: ignore[list-item]

    def test_boolean_element_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_average([True, 90])  # type: ignore[list-item]


class TestCalculateAverageAddedEdgeCases(unittest.TestCase):
    """Additional edge-case tests added after manual review."""

    def test_decimal_floating_point_precision(self) -> None:
        self.assertAlmostEqual(calculate_average([0.1, 0.2, 0.3]), 0.2, places=7)

    def test_false_boolean_mixed_in_list_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_average([85, False, 95])  # type: ignore[list-item]

    def test_none_element_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_average([80, None, 90])  # type: ignore[list-item]

    def test_non_list_inputs_raise_type_error(self) -> None:
        for invalid_input in (None, "90", 90, (80, 90), {"mark": 80}):
            with self.subTest(invalid_input=invalid_input):
                with self.assertRaises(TypeError):
                    calculate_average(invalid_input)  # type: ignore[arg-type]

    def test_mixed_int_and_float_marks(self) -> None:
        self.assertAlmostEqual(calculate_average([80, 85.5, 90]), 85.1666667, places=6)

    def test_very_large_values(self) -> None:
        large_marks = [10**12, 2 * 10**12, 3 * 10**12]
        self.assertEqual(calculate_average(large_marks), 2_000_000_000_000.0)


if __name__ == "__main__":
    unittest.main()
