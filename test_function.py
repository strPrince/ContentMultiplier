#!/usr/bin/env python
"""Test script to verify generate_content function signature"""

print("Testing generate_content function...")
print("-" * 50)

try:
    # Try to import the function
    from app.services.ai import generate_content
    print("✓ Successfully imported generate_content")
    
    # Check the function signature
    import inspect
    sig = inspect.signature(generate_content)
    print(f"✓ Function signature: {sig}")
    print(f"✓ Parameters: {list(sig.parameters.keys())}")
    
    # Verify image_path parameter exists
    if 'image_path' in sig.parameters:
        print("✓ 'image_path' parameter EXISTS")
        print("\nThe function is correct! The issue must be:")
        print("1. Server not restarted after code changes")
        print("2. Python cache files (.pyc) not cleared")
        print("\nSOLUTION:")
        print("1. Stop server (Ctrl+C)")
        print("2. Delete __pycache__ folders")
        print("3. Restart server")
    else:
        print("✗ 'image_path' parameter MISSING")
        print("The function definition needs to be fixed!")
        
except ImportError as e:
    print(f"✗ Import error: {e}")
    print("\nThis is likely due to missing dependencies.")
    print("Run: pip install flask-pymongo python-dotenv google-generativeai requests beautifulsoup4")
    
except Exception as e:
    print(f"✗ Unexpected error: {e}")
    import traceback
    traceback.print_exc()

print("-" * 50)
