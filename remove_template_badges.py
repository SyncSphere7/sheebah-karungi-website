#!/usr/bin/env python3
import re

files_to_clean = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
    "sienna.framer.photos/enquire.html",
    "sienna.framer.photos/articles.html",
    "sienna.framer.photos/gallery/grid.html",
    "sienna.framer.photos/gallery/list.html",
]

print("Removing Framer template badges carefully...")

for file_path in files_to_clean:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_length = len(content)
        
        # Remove the Buy Template button container
        # Pattern: <div class="framer-a59dhd-container"...>...</div>
        pattern1 = r'<div class="framer-a59dhd-container"[^>]*>.*?</div></div>'
        content = re.sub(pattern1, '', content, flags=re.DOTALL)
        
        # Remove the template overlay div
        pattern2 = r'<div id="template-overlay"></div>'
        content = re.sub(pattern2, '', content)
        
        new_length = len(content)
        removed = original_length - new_length
        
        if removed > 0:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ {file_path}: Removed {removed} characters")
        else:
            print(f"  {file_path}: No badges found")
            
    except FileNotFoundError:
        print(f"  {file_path}: File not found, skipping")
    except Exception as e:
        print(f"✗ {file_path}: Error - {e}")

print("\n✅ Done! Template badges removed.")
