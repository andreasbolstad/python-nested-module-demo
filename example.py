"""
Example usage of myproject - demonstrating the clean API.

Notice how we can import from the top level (myproject) even though
the actual implementations are deeply nested in the module structure:
- DataProcessor is at: myproject.core.services.data.processor
- DataValidator is at: myproject.core.services.data.validator
- Formatters are at: myproject.utils.helpers.formatters

But we can simply: from myproject import DataProcessor, DataValidator, ...
"""

# Clean import from top level - no need to know the nested structure!
from myproject import DataProcessor, DataValidator, format_output, format_json


def main():
    """Demonstrate the clean API usage."""
    
    print("=" * 60)
    print("MYPROJECT - CLEAN API DEMONSTRATION")
    print("=" * 60)
    print()
    
    # Sample data
    sample_data = [
        {'name': 'Alice', 'age': 30, 'score': 95.5},
        {'name': 'Bob', 'age': 25, 'score': 87.3},
        {'name': 'Charlie', 'age': 35, 'score': 92.1},
    ]
    
    # Example 1: Data Validation
    print("1. DATA VALIDATION")
    print("-" * 60)
    
    validator = DataValidator(required_fields={'name', 'age'})
    
    try:
        is_valid = validator.validate(sample_data)
        print(f"✓ Data validation passed: {is_valid}")
        print(f"  Validations performed: {validator.validation_count}")
    except Exception as e:
        print(f"✗ Validation failed: {e}")
    
    print()
    
    # Example 2: Data Processing
    print("2. DATA PROCESSING")
    print("-" * 60)
    
    processor = DataProcessor(name="DemoProcessor")
    result = processor.process(sample_data)
    
    print(f"✓ Processed {result['count']} items")
    print(f"  Processor: {result['processor']}")
    print(f"  Batch number: {result['batch_number']}")
    print(f"  Numeric summary: {result['numeric_summary']}")
    
    print()
    
    # Example 3: Output Formatting
    print("3. FORMATTED OUTPUT")
    print("-" * 60)
    
    print("\nUsing format_output():")
    print(format_output(result))
    
    print("\n\nUsing format_json():")
    print(format_json(result))
    
    print()
    
    # Example 4: Demonstrate the internal structure is still accessible
    print("4. INTERNAL MODULE ACCESS (optional)")
    print("-" * 60)
    
    # You CAN still access the deeply nested structure if needed
    from myproject.core.services.data import processor as processor_module
    print(f"✓ Direct module access works: {processor_module.__name__}")
    
    # But this is hidden from wildcard imports
    print("\nTry: from myproject import *")
    print("Only these are imported:", end=" ")
    
    import myproject
    print(myproject.__all__)
    
    print()
    print("=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)


if __name__ == '__main__':
    main()
