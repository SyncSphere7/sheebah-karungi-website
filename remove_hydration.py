#!/usr/bin/env python3
"""
Remove Framer hydration scripts from all HTML files while preserving animations
"""

import os
import re
from pathlib import Path

def remove_framer_hydration(html_content):
    """Remove Framer React/hydration scripts but keep CSS animations"""
    
    # Remove the massive modulepreload line with all Framer bundles
    # This is the line that loads React, motion, framer modules, etc.
    pattern = r'<link rel="modulepreload"[^>]*framerusercontent\.com[^>]*>.*?<script type="module"[^>]*framerusercontent\.com[^>]*></script>'
    html_content = re.sub(pattern, '<!-- Framer JavaScript bundles removed to prevent content hydration -->', html_content, flags=re.DOTALL)
    
    # Also remove individual modulepreload links if they exist separately
    html_content = re.sub(r'<link rel="modulepreload"[^>]*framerusercontent\.com[^>]*>', '', html_content)
    
    # Remove the main Framer script bundle
    html_content = re.sub(r'<script[^>]*data-framer-bundle="main"[^>]*></script>', '', html_content)
    
    return html_content

def process_html_file(filepath):
    """Process a single HTML file"""
    print(f"Processing: {filepath}")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if file has Framer scripts
        if 'framerusercontent.com' not in content:
            print(f"  ✓ No Framer scripts found")
            return
        
        # Remove hydration scripts
        new_content = remove_framer_hydration(content)
        
        # Write back
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"  ✓ Removed Framer hydration scripts")
        
    except Exception as e:
        print(f"  ✗ Error: {e}")

def main():
    base_dir = Path("/Users/syncsphere/Desktop/Sheebah Karungi/sienna.framer.photos")
    
    # Find all HTML files
    html_files = list(base_dir.glob("**/*.html"))
    
    print(f"\nFound {len(html_files)} HTML files\n")
    
    for html_file in html_files:
        process_html_file(html_file)
    
    print("\n✅ Done! All Framer hydration scripts removed.")
    print("CSS animations and inline styles are preserved.")
    print("Now refresh your browser with Cmd + Shift + R")

if __name__ == "__main__":
    main()
