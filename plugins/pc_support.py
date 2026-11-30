"""Read-only hardware inventory and cautious, workload-aware PC guidance."""
from __future__ import annotations

import json
import platform
import subprocess


_INVENTORY_SCRIPT = r"""
$ErrorActionPreference = 'Stop'
$cpu = @(Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | ForEach-Object { $_.Name.Trim() })
$computer = Get-CimInstance Win32_ComputerSystem -ErrorAction SilentlyContinue
$board = Get-CimInstance Win32_BaseBoard -ErrorAction SilentlyContinue
$memory = @(Get-CimInstance Win32_PhysicalMemory -ErrorAction SilentlyContinue | ForEach-Object {
    [pscustomobject]@{
        capacity_gb = [math]::Round($_.Capacity / 1GB, 1)
        speed_mhz = $_.ConfiguredClockSpeed
        manufacturer = $_.Manufacturer
    }
})
$gpus = @(Get-CimInstance Win32_VideoController -ErrorAction SilentlyContinue | ForEach-Object {
    [pscustomobject]@{
        name = $_.Name
        driver_version = $_.DriverVersion
        resolution = if ($_.CurrentHorizontalResolution -and $_.CurrentVerticalResolution) {
            "$($_.CurrentHorizontalResolution)x$($_.CurrentVerticalResolution)"
        } else { $null }
    }
})
$disks = @(Get-CimInstance Win32_DiskDrive -ErrorAction SilentlyContinue | ForEach-Object {
    [pscustomobject]@{
        model = $_.Model
        interface = $_.InterfaceType
        size_gb = [math]::Round($_.Size / 1GB, 1)
    }
})
$monitors = @(Get-CimInstance -Namespace root\wmi -ClassName WmiMonitorID -ErrorAction SilentlyContinue | ForEach-Object {
    [pscustomobject]@{
        name = -join ($_.UserFriendlyName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ })
        manufacturer = -join ($_.ManufacturerName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ })
    }
})
[pscustomobject]@{
    computer = $computer.Manufacturer + ' ' + $computer.Model
    cpu = $cpu
    motherboard = $board.Manufacturer + ' ' + $board.Product
    ram_total_gb = if ($computer.TotalPhysicalMemory) { [math]::Round($computer.TotalPhysicalMemory / 1GB, 1) } else { $null }
    memory_modules = $memory
    gpus = $gpus
    disks = $disks
    monitors = $monitors
} | ConvertTo-Json -Depth 5 -Compress
"""

_GOALS = {"balanced", "performance", "image_quality", "quiet"}


PLUGIN = {
    "name": "pc_support",
    "description": (
        "Local PC-support companion. Use operation 'inventory' to identify this "
        "Windows PC's CPU, motherboard, RAM, GPU, disks and detected monitors; use "
        "'recommend' for cautious guidance tailored to the detected parts and the "
        "user's goal (balanced, performance, image quality, or quiet). This tool is "
        "read-only: it never changes settings. For NVIDIA/display changes, explain "
        "the exact proposed setting and tradeoff, get the user's explicit approval, "
        "then use the NVIDIA App/Control Panel or Windows Settings UI and verify."
    ),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "operation": {
                "type": "STRING",
                "enum": ["inventory", "recommend"],
                "description": "Read the hardware inventory or create recommendations.",
            },
            "goal": {
                "type": "STRING",
                "enum": ["balanced", "performance", "image_quality", "quiet"],
                "description": "Desired tradeoff; required for recommendations when known.",
            },
            "application": {
                "type": "STRING",
                "description": "Optional game or application to tailor recommendations for.",
            },
        },
        "required": ["operation"],
    },
}


def _collect_hardware() -> dict:
    if platform.system() != "Windows":
        raise RuntimeError("Hardware inventory is currently supported on Windows only.")

    completed = subprocess.run(
        [
            "powershell.exe",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            "[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new(); "
            + _INVENTORY_SCRIPT,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
        check=True,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    output = completed.stdout.strip()
    if not output:
        detail = completed.stderr.strip() or "Windows returned no hardware data."
        raise RuntimeError(detail)
    inventory = json.loads(output)
    if not isinstance(inventory, dict):
        raise RuntimeError("Windows returned hardware data in an unexpected format.")
    return inventory


def _display_value(value) -> str:
    if value is None or value == "":
        return "not reported"
    if isinstance(value, list):
        return ", ".join(_display_value(item) for item in value) or "not detected"
    return str(value)


def _inventory_report(inventory: dict) -> str:
    lines = [
        "Detected PC hardware (read-only Windows inventory):",
        f"- Computer: {_display_value(inventory.get('computer'))}",
        f"- CPU: {_display_value(inventory.get('cpu'))}",
        f"- Motherboard: {_display_value(inventory.get('motherboard'))}",
        f"- RAM: {_display_value(inventory.get('ram_total_gb'))} GB total",
    ]

    for module in inventory.get("memory_modules") or []:
        if isinstance(module, dict):
            details = [f"{_display_value(module.get('capacity_gb'))} GB"]
            if module.get("speed_mhz"):
                details.append(f"{module['speed_mhz']} MHz")
            lines.append("- Memory module: " + ", ".join(details))

    for gpu in inventory.get("gpus") or []:
        if isinstance(gpu, dict):
            details = [_display_value(gpu.get("name"))]
            if gpu.get("driver_version"):
                details.append(f"driver {gpu['driver_version']}")
            if gpu.get("resolution"):
                details.append(f"display output {gpu['resolution']}")
            lines.append("- GPU: " + "; ".join(details))

    for disk in inventory.get("disks") or []:
        if isinstance(disk, dict):
            lines.append(
                f"- Disk: {_display_value(disk.get('model'))}; "
                f"{_display_value(disk.get('size_gb'))} GB; "
                f"{_display_value(disk.get('interface'))}"
            )

    for monitor in inventory.get("monitors") or []:
        if isinstance(monitor, dict) and (monitor.get("name") or monitor.get("manufacturer")):
            lines.append(
                f"- Monitor: {_display_value(monitor.get('name'))} "
                f"({_display_value(monitor.get('manufacturer'))})"
            )

    lines.append(
        "Monitor refresh rate and HDR/G-SYNC support are not reliably exposed by "
        "this inventory; verify them in Windows/NVIDIA display settings before "
        "recommending values."
    )
    return "\n".join(lines)


def _recommendations(inventory: dict, goal: str, application: str) -> str:
    goal = goal.strip().lower()
    if goal not in _GOALS:
        choices = ", ".join(sorted(_GOALS))
        return f"Choose a goal ({choices}) before I tailor PC settings."

    report = _inventory_report(inventory)
    gpus = inventory.get("gpus") or []
    has_nvidia = any(
        isinstance(gpu, dict) and "nvidia" in str(gpu.get("name", "")).lower()
        for gpu in gpus
    )
    ram_total = inventory.get("ram_total_gb")
    subject = f" for {application.strip()}" if application.strip() else ""

    advice = {
        "balanced": [
            "Keep global GPU settings at their defaults; tune a per-game/application profile instead.",
            "Use the monitor's native resolution and select its highest verified supported refresh rate.",
            "Use the NVIDIA App's per-game Optimize option only after reviewing the proposed values.",
        ],
        "performance": [
            "Tune only the named game's profile; test one change at a time and compare frame rate and frame-time stability.",
            "Use DLSS or other upscaling/frame-generation options only when the game and GPU support them.",
            "Avoid forcing maximum-performance or global low-latency settings; they can increase heat/power or worsen other apps.",
        ],
        "image_quality": [
            "Start at the monitor's native resolution; enable HDR only if the monitor supports it and Windows HDR is calibrated.",
            "Use per-game anti-aliasing, texture and upscaling settings; do not force incompatible overrides globally.",
            "Enable G-SYNC/VRR only after verifying that the display and connection support it.",
        ],
        "quiet": [
            "Use a per-game frame-rate cap near the monitor's verified refresh rate; lower it further if reduced heat/noise matters more than responsiveness.",
            "Keep GPU power and fan control on their normal/automatic settings; do not undervolt, overclock or set a fan curve blindly.",
            "Check temperatures and fan noise during the actual workload before changing cooling settings.",
        ],
    }[goal]

    if not has_nvidia:
        advice.append(
            "No NVIDIA GPU was identified, so NVIDIA App/Control Panel GPU settings may not apply."
        )
    if isinstance(ram_total, (int, float)) and ram_total <= 16:
        advice.append(
            "The detected RAM is 16 GB or less; check memory use during the target workload "
            "before considering an upgrade."
        )

    return (
        report
        + f"\n\nSuggested starting point{subject} (goal: {goal}):\n"
        + "\n".join(f"- {item}" for item in advice)
        + "\n\nA true bottleneck/optimal profile also depends on the exact application, "
        "monitor capabilities and your FPS/quality/noise priorities. These are "
        "recommendations only; I will not change settings until you approve the "
        "specific proposed values."
    )


def run(parameters: dict, player=None, session_memory=None) -> str:
    operation = str(parameters.get("operation", "")).strip().lower()
    if operation not in {"inventory", "recommend"}:
        return "Choose operation 'inventory' or 'recommend'."

    goal = str(parameters.get("goal", "balanced"))
    if operation == "recommend" and goal.strip().lower() not in _GOALS:
        return "Choose goal balanced, performance, image_quality, or quiet."

    application = str(parameters.get("application", ""))
    if len(application) > 120:
        return "The application name must be 120 characters or fewer."

    try:
        inventory = _collect_hardware()
    except (OSError, subprocess.SubprocessError, json.JSONDecodeError, RuntimeError) as exc:
        return f"I could not read the PC hardware inventory: {exc}"

    if operation == "inventory":
        return _inventory_report(inventory)
    return _recommendations(inventory, goal, application)
