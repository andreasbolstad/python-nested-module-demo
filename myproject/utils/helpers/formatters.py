"""
Formatters module - provides output formatting utilities.

This module is deeply nested at: myproject.utils.helpers.formatters
But users can import directly: from myproject import format_output, format_json
"""

import json
from typing import Any, Dict


def format_output(data: Dict[str, Any], indent: int = 2) -> str:
    """
    Format data as a pretty-printed string.
    
    Args:
        data: Dictionary to format
        indent: Number of spaces for indentation
        
    Returns:
        Formatted string representation
    """
    lines = []
    lines.append("=" * 50)
    lines.append("DATA SUMMARY")
    lines.append("=" * 50)
    
    for key, value in data.items():
        if isinstance(value, dict):
            lines.append(f"\n{key.upper()}:")
            for sub_key, sub_value in value.items():
                lines.append(f"{' ' * indent}{sub_key}: {sub_value}")
        elif isinstance(value, list):
            lines.append(f"\n{key.upper()}: [{len(value)} items]")
            for idx, item in enumerate(value[:3]):  # Show first 3 items
                lines.append(f"{' ' * indent}[{idx}]: {item}")
            if len(value) > 3:
                lines.append(f"{' ' * indent}... and {len(value) - 3} more")
        else:
            lines.append(f"{key}: {value}")
    
    lines.append("=" * 50)
    return "\n".join(lines)


def format_json(data: Dict[str, Any], indent: int = 2) -> str:
    """
    Format data as pretty-printed JSON.
    
    Args:
        data: Dictionary to format
        indent: Number of spaces for indentation
        
    Returns:
        JSON formatted string
    """
    return json.dumps(data, indent=indent, sort_keys=True)


def _internal_helper(value: Any) -> str:
    """
    Internal helper function - not exposed in __all__.
    
    This demonstrates that not everything needs to be public.
    """
    return f"Internal: {value}"
