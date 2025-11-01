#!/usr/bin/env python3
import os
from pathlib import Path

# Additional text replacements for tagline
tagline_replacements = [
    # Add Queen Karma tagline where appropriate
    ("Uganda's Queen of Music &amp; Female Empowerment", "Uganda's Queen of Music &amp; Female Empowerment - Queen Karma"),
    ("Uganda's Queen of Music & Female Empowerment", "Uganda's Queen of Music & Female Empowerment - Queen Karma"),
]

# Find all HTML files
html_files = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
]

print(f"Adding Queen Karma tagline...")

for file_path in html_files:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} - not found")
        continue
        
    print(f"Processing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Apply tagline replacements
        for old, new in tagline_replacements:
            if old in content:
                content = content.replace(old, new)
                print(f"  ✓ Added Queen Karma tagline")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

print("Done!")
