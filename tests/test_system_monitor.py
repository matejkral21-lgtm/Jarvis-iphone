import unittest
from unittest.mock import patch

from actions import system_monitor


class SystemMonitorTests(unittest.TestCase):
    def test_high_gpu_temperature_prompts_manual_msi_review(self):
        memory = type("Memory", (), {"percent": 40.0})()
        monitor = system_monitor.SystemMonitor()
        with (
            patch.object(system_monitor.psutil, "cpu_percent", return_value=20.0),
            patch.object(system_monitor.psutil, "virtual_memory", return_value=memory),
            patch.object(system_monitor, "_get_cpu_temp", return_value=-1.0),
            patch.object(system_monitor, "_get_gpu_usage", return_value=60.0),
            patch.object(system_monitor, "_get_gpu_temperature", return_value=86.0),
        ):
            alert = monitor.check()

        self.assertIn("GPU temperature is high at 86°C", alert)
        self.assertIn("ask whether they want MSI Center opened", alert)
        self.assertIn("Never change fan settings automatically", alert)

    def test_periodic_status_is_rate_limited_and_reports_available_sensors(self):
        monitor = system_monitor.SystemMonitor(status_report_interval=1800)
        monitor._last_status_report -= 1801
        status = {
            "cpu_percent": 12.0,
            "ram_percent": 45.0,
            "ram_used_gb": 7.2,
            "ram_total_gb": 16.0,
            "cpu_temp_c": 54.0,
            "gpu_percent": 30.0,
            "gpu_temp_c": 62.0,
            "gpu_fan_percent": 40.0,
            "uptime": "2h 5m",
            "process_count": 120,
        }
        with patch.object(system_monitor, "get_system_status", return_value=status):
            report = monitor.periodic_status()
            next_report = monitor.periodic_status()

        self.assertIn("CPU temperature 54°C", report)
        self.assertIn("GPU temperature 62°C", report)
        self.assertIn("GPU fan 40%", report)
        self.assertIsNone(next_report)


if __name__ == "__main__":
    unittest.main()
