import unittest
from app import calculate_average, calculate_grade, get_result


class TestStudentResult(unittest.TestCase):

    def test_calculate_average(self):
        self.assertEqual(calculate_average([80, 90, 70]), 80)

    def test_calculate_grade(self):
        self.assertEqual(calculate_grade(95), "A")

    def test_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([80, 120])

    def test_negative_marks(self):
        with self.assertRaises(ValueError):
            calculate_average([-10, 80])

    def test_invalid_data_type(self):
        with self.assertRaises(ValueError):
            calculate_average([80, "hello"])

    def test_complete_student_result(self):
        result = get_result([80, 90, 70])
        self.assertEqual(result["average"], 80)
        self.assertEqual(result["grade"], "B")
        self.assertEqual(result["status"], "Pass")

    def test_student_fail_result(self):
        result = get_result([80, 20, 70])
        self.assertEqual(result["status"], "Fail")


if __name__ == "__main__":
    unittest.main()