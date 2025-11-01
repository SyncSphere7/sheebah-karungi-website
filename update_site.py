#!/usr/bin/env python3
import os
import re
from pathlib import Path

# Define all replacements
replacements = [
    # Meta descriptions
    ("London-based creator of striking visuals &amp; timeless stories.", "Uganda's Queen of Music &amp; Female Empowerment"),
    ("London-based creator of striking visuals & timeless stories.", "Uganda's Queen of Music & Female Empowerment"),
    
    # Titles
    ("<title>Sienna</title>", "<title>Sheebah Karungi</title>"),
    ("<title>About - Sienna</title>", "<title>About - Sheebah Karungi</title>"),
    ("<title>Gallery - Sienna</title>", "<title>Performances - Sheebah Karungi</title>"),
    ("<title>Articles - Sienna</title>", "<title>News - Sheebah Karungi</title>"),
    ("<title>Enquire - Sienna</title>", "<title>Book Me - Sheebah Karungi</title>"),
    
    # Open Graph titles
    ('<meta property="og:title" content="Sienna">', '<meta property="og:title" content="Sheebah Karungi">'),
    ('<meta property="og:title" content="About - Sienna">', '<meta property="og:title" content="About - Sheebah Karungi">'),
    ('<meta property="og:title" content="Gallery - Sienna">', '<meta property="og:title" content="Performances - Sheebah Karungi">'),
    ('<meta property="og:title" content="Articles - Sienna">', '<meta property="og:title" content="News - Sheebah Karungi">'),
    ('<meta property="og:title" content="Enquire - Sienna">', '<meta property="og:title" content="Book Me - Sheebah Karungi">'),
    
    # Twitter titles
    ('<meta name="twitter:title" content="Sienna">', '<meta name="twitter:title" content="Sheebah Karungi">'),
    ('<meta name="twitter:title" content="About - Sienna">', '<meta name="twitter:title" content="About - Sheebah Karungi">'),
    ('<meta name="twitter:title" content="Gallery - Sienna">', '<meta name="twitter:title" content="Performances - Sheebah Karungi">'),
    ('<meta name="twitter:title" content="Articles - Sienna">', '<meta name="twitter:title" content="News - Sheebah Karungi">'),
    ('<meta name="twitter:title" content="Enquire - Sienna">', '<meta name="twitter:title" content="Book Me - Sheebah Karungi">'),
    
    # Navigation menu text
    (">Gallery<", ">Performances<"),
    (">Articles<", ">News<"),
    (">Enquire<", ">Book Me<"),
    
    # Logo alt text
    ('alt="Sienna logo"', 'alt="Sheebah Karungi logo"'),
    ('alt="Sienna minimal portrait"', 'alt="Sheebah Karungi portrait"'),
    ('alt="Sienna aesthetic portrait"', 'alt="Sheebah Karungi portrait"'),
    ('alt="Sienna wearing hat"', 'alt="Sheebah Karungi portrait"'),
]

# Find all HTML files
html_files = list(Path("sienna.framer.photos").rglob("*.html"))

print(f"Found {len(html_files)} HTML files to process")

for file_path in html_files:
    print(f"Processing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Apply all replacements
        for old, new in replacements:
            content = content.replace(old, new)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

print("Done!")
