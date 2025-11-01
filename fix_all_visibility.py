#!/usr/bin/env python3
"""
Comprehensive visibility fix for ALL HTML files
Fixes opacity:0, opacity:0.001, and visibility:hidden issues
"""

import os
import re
from pathlib import Path

# Directory containing HTML files
html_dir = Path("sienna.framer.photos")

def fix_html_visibility(content):
    """Fix all visibility issues in HTML content"""
    changes_made = []
    
    # Fix 1: Change opacity:0.001 to opacity:1
    if 'opacity:0.001' in content:
        count = content.count('opacity:0.001')
        content = content.replace('opacity:0.001', 'opacity:1')
        changes_made.append(f"Fixed {count} opacity:0.001 instances")
    
    # Fix 2: Change opacity:0 to opacity:1 (but not opacity:0.06, opacity:0.04, etc.)
    pattern = r'opacity:0(?![.\d])'
    matches = re.findall(pattern, content)
    if matches:
        content = re.sub(pattern, 'opacity:1', content)
        changes_made.append(f"Fixed {len(matches)} opacity:0 instances")
    
    # Fix 3: Remove visibility:hidden
    if 'visibility:hidden' in content or 'visibility: hidden' in content:
        count = content.count('visibility:hidden') + content.count('visibility: hidden')
        content = content.replace('visibility:hidden', '')
        content = content.replace('visibility: hidden', '')
        changes_made.append(f"Removed {count} visibility:hidden instances")
    
    # Fix 4: Change display:none to display:block (be careful with this)
    # Only fix specific framer-appear related display:none
    pattern = r'data-framer-appear-id="[^"]*"[^>]*style="[^"]*display:none'
    if re.search(pattern, content):
        count = len(re.findall(pattern, content))
        content = re.sub(r'display:none', 'display:block', content)
        changes_made.append(f"Fixed {count} display:none instances")
    
    return content, changes_made

def main():
    """Process all HTML files"""
    
    if not html_dir.exists():
        print(f"❌ Directory {html_dir} not found!")
        return
    
    # Find all HTML files recursively
    html_files = list(html_dir.rglob("*.html"))
    
    if not html_files:
        print(f"❌ No HTML files found in {html_dir}")
        return
    
    print(f"🔍 Found {len(html_files)} HTML files")
    print(f"🔧 Fixing visibility issues...\n")
    
    total_files_modified = 0
    all_changes = []
    
    for html_file in sorted(html_files):
        try:
            # Read file
            with open(html_file, 'r', encoding='utf-8') as f:
                original_content = f.read()
            
            # Fix visibility issues
            fixed_content, changes = fix_html_visibility(original_content)
            
            # Only write if changes were made
            if changes and fixed_content != original_content:
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(fixed_content)
                
                total_files_modified += 1
                relative_path = html_file.relative_to(html_dir)
                print(f"✅ {relative_path}")
                for change in changes:
                    print(f"   └─ {change}")
                all_changes.extend(changes)
            
        except Exception as e:
            print(f"❌ Error processing {html_file}: {e}")
    
    print(f"\n" + "="*60)
    print(f"✨ COMPLETE!")
    print(f"📊 Files modified: {total_files_modified}/{len(html_files)}")
    
    # Summary of changes
    opacity_001_total = sum(int(c.split()[1]) for c in all_changes if 'opacity:0.001' in c)
    opacity_0_total = sum(int(c.split()[1]) for c in all_changes if 'opacity:0 ' in c)
    visibility_total = sum(int(c.split()[1]) for c in all_changes if 'visibility:hidden' in c)
    
    print(f"\n📈 Total changes:")
    print(f"   • opacity:0.001 → opacity:1: {opacity_001_total} instances")
    print(f"   • opacity:0 → opacity:1: {opacity_0_total} instances")
    print(f"   • visibility:hidden removed: {visibility_total} instances")
    print("="*60)

if __name__ == "__main__":
    main()
