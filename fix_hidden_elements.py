#!/usr/bin/env python3
"""
Fix hidden elements that were supposed to be animated
"""

import os
import re

def fix_hidden_elements(directory):
    """Remove inline opacity:0 and visibility:hidden styles"""
    
    html_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.html'):
                html_files.append(os.path.join(root, file))
    
    print(f"Found {len(html_files)} HTML files")
    
    for file_path in html_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            
            # Replace opacity:0 with opacity:1 in inline styles
            content = re.sub(r'opacity:\s*0\s*;', 'opacity:1;', content)
            
            # Remove visibility:hidden from inline styles
            content = re.sub(r'visibility:\s*hidden\s*;', '', content)
            
            # Also handle will-change:transform with opacity:0
            content = re.sub(r'will-change:transform;opacity:\s*0\s*;', 'will-change:transform;opacity:1;', content)
            
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✓ Fixed hidden elements in {os.path.basename(file_path)}")
            else:
                print(f"  No hidden elements in {os.path.basename(file_path)}")
                
        except Exception as e:
            print(f"✗ Error processing {file_path}: {e}")
    
    print("\nDone! All hidden animation elements are now visible.")

if __name__ == "__main__":
    directory = "sienna.framer.photos"
    
    if os.path.exists(directory):
        fix_hidden_elements(directory)
    else:
        print(f"Directory {directory} not found")
