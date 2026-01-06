"""
Data processor module - handles data transformation and processing.

This module is deeply nested at: myproject.core.services.data.processor
But users can import directly: from myproject import DataProcessor
"""

from typing import List, Dict, Any


class DataProcessor:
    """
    A data processor that transforms and aggregates data.
    
    This class demonstrates functionality that's deeply nested in the
    module structure but exposed cleanly at the top level.
    """
    
    def __init__(self, name: str = "DefaultProcessor"):
        self.name = name
        self._processed_count = 0
    
    def process(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Process a list of data dictionaries and return aggregated results.
        
        Args:
            data: List of dictionaries to process
            
        Returns:
            Dictionary with processed results
        """
        self._processed_count += 1
        
        if not data:
            return {
                'count': 0,
                'items': [],
                'processor': self.name,
                'batch_number': self._processed_count
            }
        
        # Simple aggregation example
        numeric_fields = self._extract_numeric_fields(data)
        
        return {
            'count': len(data),
            'items': data,
            'numeric_summary': numeric_fields,
            'processor': self.name,
            'batch_number': self._processed_count
        }
    
    def _extract_numeric_fields(self, data: List[Dict[str, Any]]) -> Dict[str, float]:
        """Extract and calculate statistics for numeric fields."""
        numeric_values = {}
        
        for item in data:
            for key, value in item.items():
                if isinstance(value, (int, float)):
                    if key not in numeric_values:
                        numeric_values[key] = []
                    numeric_values[key].append(value)
        
        # Calculate averages
        return {
            f"{key}_avg": sum(values) / len(values)
            for key, values in numeric_values.items()
            if values
        }
    
    def reset_counter(self):
        """Reset the processed batch counter."""
        self._processed_count = 0
    
    @property
    def processed_count(self) -> int:
        """Get the number of batches processed."""
        return self._processed_count
