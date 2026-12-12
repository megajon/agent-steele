import platform
from datetime import datetime

from agents import function_tool


@function_tool
def get_current_datetime() -> str:
    """Get the current local date, time, and timezone."""
    return datetime.now().astimezone().isoformat()


@function_tool
def get_system_info() -> dict[str, str]:
    """Get information about the computer running Agent Steele."""
    return {
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
    }