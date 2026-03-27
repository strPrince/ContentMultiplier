# Quick fix script to clear Python cache and restart
import os
import shutil
import sys

# Remove all __pycache__ directories
for root, dirs, files in os.walk('.'):
    if '__pycache__' in dirs:
        cache_path = os.path.join(root, '__pycache__')
        print(f"Removing {cache_path}")
        shutil.rmtree(cache_path)

# Remove .pyc files
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.pyc'):
            file_path = os.path.join(root, file)
            print(f"Removing {file_path}")
            os.remove(file_path)

print("Cache cleared! Please restart the server: python app.py")
