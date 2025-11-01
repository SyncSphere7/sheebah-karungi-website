#!/usr/bin/env python3
import os
import re

def polish_details():
    """Final polish of photography references"""
    
    replacements = {
        # Photography framing language
        'Where Every Frame Tells a Story': 'Where Every Performance Tells a Story',
        'every frame is captured': 'every moment is captured',
        
        # Shoot references
        'street shots': 'street performance',
        'Streetwear Shoot': 'Streetwear Video',
        'streetwear shoot': 'streetwear video',
        'Shoot in Uganda': 'Video in Uganda',
        'shoot in Uganda': 'video in Uganda',
    }
    
    base_dir = 'sienna.framer.photos'
    files_modified = []
    total_replacements = 0
    
    # Process all HTML files
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    original_content = content
                    file_changes = 0
                    
                    # Apply replacements
                    for old, new in replacements.items():
                        if old in content:
                            count = content.count(old)
                            content = content.replace(old, new)
                            file_changes += count
                            print(f"  {file}: '{old}' → '{new}' ({count}x)")
                    
                    # Write back if changed
                    if content != original_content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(content)
                        files_modified.append(file)
                        total_replacements += file_changes
                
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
    
    print(f"\n✅ Polished {len(files_modified)} files with {total_replacements} replacements")
    print(f"Files modified: {', '.join(files_modified)}")

if __name__ == '__main__':
    polish_details()
