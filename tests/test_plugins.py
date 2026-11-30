import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from plugins import calculator, task_list


class CalculatorTests(unittest.TestCase):
    def test_calculates_arithmetic_and_math_functions(self):
        self.assertEqual(calculator.calculate("sqrt(81) + 4**2"), 25)
        self.assertAlmostEqual(calculator.calculate("sin(pi / 2)"), 1)

    def test_rejects_code_execution_and_non_math_syntax(self):
        result = calculator.run({"expression": "__import__('os').getcwd()"})
        self.assertIn("could not calculate", result)

    def test_rejects_unbounded_exponents(self):
        result = calculator.run({"expression": "2**101"})
        self.assertIn("Exponents must be", result)


class TaskListTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "tasks.json"
        self.path_patch = patch.object(task_list, "TASKS_FILE", self.path)
        self.path_patch.start()
        self.addCleanup(self.path_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)

    def test_add_list_and_complete_persistently(self):
        added = task_list.run({"operation": "add", "title": "  Buy milk  "})
        task_id = added.split()[2].rstrip(":")
        self.assertIn("Buy milk", added)
        self.assertIn(task_id, task_list.run({"operation": "list"}))

        completed = task_list.run({"operation": "complete", "task_id": task_id})
        self.assertIn("Completed task", completed)
        self.assertEqual(task_list.run({"operation": "list"}), "There are no tasks to show.")
        self.assertIn(
            "[done] Buy milk",
            task_list.run({"operation": "list", "include_completed": True}),
        )

    def test_ambiguous_title_does_not_complete_any_task(self):
        task_list.run({"operation": "add", "title": "Call Alex"})
        task_list.run({"operation": "add", "title": "Call Alex"})

        result = task_list.run({"operation": "complete", "title": "Call Alex"})
        self.assertIn("multiple tasks", result)
        self.assertEqual(task_list.run({"operation": "list"}).count("[open]"), 2)


if __name__ == "__main__":
    unittest.main()
