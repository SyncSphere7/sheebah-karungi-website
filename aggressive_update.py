#!/usr/bin/env python3
import os
import re
from pathlib import Path

# Comprehensive text replacements - being very aggressive
body_replacements = [
    # Testimonials - replace Sienna mentions in testimonial text
    ("Sienna's work is truly remarkable", "Sheebah's performances are truly remarkable"),
    ("Sienna has an extraordinary ability", "Sheebah has an extraordinary ability"),
    ("Working with Sienna was an unforgettable experience", "Working with Sheebah was an unforgettable experience"),
    ("Sienna made me feel completely at ease", "Sheebah made me feel completely at ease"),
    
    # Copyright in footer (but NOT the logo SVG)
    ("© 2025. Sienna rights reserved.", "© 2025 Sheebah Karungi. All rights reserved."),
    
    # Any remaining alt text
    ('alt="Sienna portrait"', 'alt="Sheebah Karungi"'),
    
    # Footer tagline
    ("Every moment holds a story waiting to be captured", "Every performance is a chance to inspire and empower"),
]

# Files to update
main_pages = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
]

print(f"Applying aggressive body content updates...")

for file_path in main_pages:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} - not found")
        continue
        
    print(f"Processing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Apply all replacements
        for old, new in body_replacements:
            if old in content:
                content = content.replace(old, new)
                print(f"  ✓ Replaced: {old[:50]}...")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

print("Done!")
