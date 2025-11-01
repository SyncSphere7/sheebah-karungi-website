#!/usr/bin/env python3
import os
import re

def remove_buy_template_badges():
    """Remove all Buy Template / Framer badges from HTML files"""
    
    base_dir = 'sienna.framer.photos'
    files_modified = []
    
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    original_content = content
                    
                    # Pattern 1: Remove the entire badge container
                    # Matches: <div class="framer-edsit8-container"...>...</div>
                    pattern1 = re.compile(
                        r'<div class="framer-edsit8-container"[^>]*>.*?</div>\s*</div>',
                        re.DOTALL
                    )
                    content = pattern1.sub('', content)
                    
                    # Pattern 2: Remove any standalone badge link
                    pattern2 = re.compile(
                        r'<a class="framer-jRtmO[^"]*"[^>]*href="https://www\.framer\.com/marketplace[^"]*"[^>]*>.*?</a>',
                        re.DOTALL
                    )
                    content = pattern2.sub('', content)
                    
                    if content != original_content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(content)
                        files_modified.append(file)
                        print(f"✓ Removed badge from: {file}")
                
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
    
    print(f"\n✅ Successfully removed badges from {len(files_modified)} files")
    if files_modified:
        print(f"Modified files: {', '.join(files_modified)}")

if __name__ == '__main__':
    remove_buy_template_badges()
