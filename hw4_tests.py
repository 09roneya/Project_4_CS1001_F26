import unittest
import hw4


class TestParseOperations(unittest.TestCase):
    def test_filtergt(self) -> None:
        result = hw4.parse_operations("filter-gt:Education.Bachelor's Degree or Higher:60")
        self.assertEqual(result,["filter-gt","Education.Bachelor's Degree or Higher",60.0])
    def test_statewithspaces(self) -> None:
        self.assertEqual(hw4.parse_operations("  filter-state : CA  "), ["filter-state", "CA"])
    def test_unknownopperation(self) -> None:
        with self.assertRaises(ValueError):
            hw4.parse_operations("banana:CA")
    def test_missingstate(self) -> None:
        with self.assertRaises(ValueError):
            hw4.parse_operations("filter-state:")
if __name__ == "__main__":
    unittest.main()