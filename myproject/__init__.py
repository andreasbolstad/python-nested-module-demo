"""
MyProject - A demonstration of clean API design with deeply nested modules.

This package exposes a simple, clean API while hiding the complexity
of the internal nested module structure.
"""

# Import from deeply nested modules
from myproject.core.services.data.processor import DataProcessor
from myproject.core.services.data.validator import DataValidator
from myproject.utils.helpers.formatters import format_output, format_json

# Define the public API - only these will be accessible with "from myproject import *"
__all__ = [
    'DataProcessor',
    'DataValidator',
    'format_output',
    'format_json',
]

# Package metadata
__version__ = '1.0.0'
__author__ = 'Demo Project'
