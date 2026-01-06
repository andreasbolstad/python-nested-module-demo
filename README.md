# MyProject - Clean API Design with Nested Modules

This project demonstrates how to create a clean, user-friendly API while maintaining a well-organized, deeply nested module structure internally.

## Project Structure

```
myproject/
├── __init__.py                          # Public API definition with __all__
├── core/
│   ├── __init__.py
│   └── services/
│       ├── __init__.py
│       └── data/
│           ├── __init__.py
│           ├── processor.py             # DataProcessor implementation
│           └── validator.py             # DataValidator implementation
└── utils/
    ├── __init__.py
    └── helpers/
        ├── __init__.py
        └── formatters.py                # Formatting functions
```

## Key Concept: Clean API with `__all__`

The actual implementations are deeply nested (e.g., `myproject.core.services.data.processor.DataProcessor`), but the top-level `__init__.py` uses `__all__` to expose a clean API:

```python
# In myproject/__init__.py
from myproject.core.services.data.processor import DataProcessor
from myproject.core.services.data.validator import DataValidator
from myproject.utils.helpers.formatters import format_output, format_json

__all__ = [
    'DataProcessor',
    'DataValidator', 
    'format_output',
    'format_json',
]
```

## Usage

### Simple Clean Imports

Users don't need to know about the internal structure:

```python
# Clean import - no need to navigate nested structure
from myproject import DataProcessor, DataValidator, format_output

# Or use wildcard import (only gets items in __all__)
from myproject import *
```

### Example Code

```python
from myproject import DataProcessor, DataValidator, format_output

# Validate data
validator = DataValidator(required_fields={'name', 'age'})
is_valid = validator.validate(data)

# Process data
processor = DataProcessor()
result = processor.process(data)

# Format output
print(format_output(result))
```

## Running the Example

```bash
python example.py
```

This will demonstrate:
1. Data validation
2. Data processing
3. Output formatting
4. How `__all__` controls the public API

## Benefits

1. **Clean API**: Users interact with a simple, flat namespace
2. **Internal Organization**: Code is logically organized in nested modules
3. **Encapsulation**: Internal implementation details are hidden
4. **Flexibility**: Internal structure can be refactored without breaking the public API
5. **Explicit Public API**: `__all__` clearly defines what's public vs private

## Best Practices Demonstrated

- Using `__all__` to define the public API
- Nested modules for logical code organization
- Clean, flat import paths for users
- Separation of public API from internal implementation
- Documentation at multiple levels
