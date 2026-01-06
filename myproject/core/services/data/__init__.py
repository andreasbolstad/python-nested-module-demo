"""
Data services - handles data processing and validation.

This is deeply nested (myproject.core.services.data) but users won't
need to know this structure thanks to the top-level __init__.py.
"""

from myproject.core.services.data.processor import DataProcessor
from myproject.core.services.data.validator import DataValidator

__all__ = ['DataProcessor', 'DataValidator']
