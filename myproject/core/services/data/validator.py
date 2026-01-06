"""
Data validator module - validates data structures.

This module is deeply nested at: myproject.core.services.data.validator
But users can import directly: from myproject import DataValidator
"""

from typing import List, Dict, Any, Set


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


class DataValidator:
    """
    A data validator that checks data against specified rules.
    
    This class demonstrates validation functionality that's deeply nested
    in the module structure but exposed cleanly at the top level.
    """
    
    def __init__(self, required_fields: Set[str] = None):
        """
        Initialize the validator.
        
        Args:
            required_fields: Set of field names that must be present in each item
        """
        self.required_fields = required_fields or set()
        self._validation_count = 0
    
    def validate(self, data: List[Dict[str, Any]], strict: bool = True) -> bool:
        """
        Validate a list of data dictionaries.
        
        Args:
            data: List of dictionaries to validate
            strict: If True, raises ValidationError on failure; if False, returns False
            
        Returns:
            True if validation passes
            
        Raises:
            ValidationError: If strict=True and validation fails
        """
        self._validation_count += 1
        
        if not isinstance(data, list):
            return self._handle_error("Data must be a list", strict)
        
        if not data:
            return self._handle_error("Data list is empty", strict)
        
        for idx, item in enumerate(data):
            if not isinstance(item, dict):
                return self._handle_error(
                    f"Item at index {idx} is not a dictionary",
                    strict
                )
            
            # Check required fields
            if self.required_fields:
                missing = self.required_fields - set(item.keys())
                if missing:
                    return self._handle_error(
                        f"Item at index {idx} missing required fields: {missing}",
                        strict
                    )
        
        return True
    
    def _handle_error(self, message: str, strict: bool) -> bool:
        """Handle validation errors based on strict mode."""
        if strict:
            raise ValidationError(message)
        return False
    
    def add_required_field(self, field: str):
        """Add a field to the required fields set."""
        self.required_fields.add(field)
    
    def remove_required_field(self, field: str):
        """Remove a field from the required fields set."""
        self.required_fields.discard(field)
    
    @property
    def validation_count(self) -> int:
        """Get the number of validations performed."""
        return self._validation_count
