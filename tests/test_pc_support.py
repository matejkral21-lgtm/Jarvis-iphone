import unittest
from unittest.mock import patch

from plugins import pc_support


_HARDWARE = {
    "computer": "Test PC",
    "cpu": ["Example CPU"],
    "motherboard": "Example Board",
    "ram_total_gb": 16,
    "memory_modules": [{"capacity_gb": 16, "speed_mhz": 3200}],
    "gpus": [{"name": "NVIDIA Example GPU", "driver_version": "1.2"}],
    "disks": [{"model": "Example SSD", "size_gb": 1000, "interface": "NVMe"}],
    "monitors": [{"name": "Example Display", "manufacturer": "Example"}],
}


class PcSupportTests(unittest.TestCase):
    def test_inventory_reports_detected_parts_and_sensor_limitations(self):
        with patch.object(pc_support, "_collect_hardware", return_value=_HARDWARE):
            report = pc_support.run({"operation": "inventory"})

        self.assertIn("Example CPU", report)
        self.assertIn("NVIDIA Example GPU", report)
        self.assertIn("Example Display", report)
        self.assertIn("refresh rate and HDR/G-SYNC support are not reliably exposed", report)

    def test_recommendations_match_goal_and_do_not_apply_changes(self):
        with patch.object(pc_support, "_collect_hardware", return_value=_HARDWARE):
            report = pc_support.run({
                "operation": "recommend",
                "goal": "quiet",
                "application": "My Game",
            })

        self.assertIn("goal: quiet", report)
        self.assertIn("for My Game", report)
        self.assertIn("16 GB or less", report)
        self.assertIn("will not change settings until you approve", report)

    def test_invalid_goal_is_rejected_before_hardware_access(self):
        with patch.object(pc_support, "_collect_hardware") as collect:
            result = pc_support.run({"operation": "recommend", "goal": "maximum"})

        collect.assert_not_called()
        self.assertIn("Choose goal", result)


if __name__ == "__main__":
    unittest.main()
