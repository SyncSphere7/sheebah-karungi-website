#!/usr/bin/env python3
import re

def fix_timeless_article():
    """Fix the-essence-of-timeless-photography.html article"""
    
    file_path = 'sienna.framer.photos/articles/the-essence-of-timeless-photography.html'
    
    replacements = {
        # Title fixes
        'The Essence of Timeless Photo': 'The Essence of Timeless Performance',
        
        # Photography → Music terminology
        'photograph': 'performance',
        'Photograph': 'Performance',
        'photographs': 'performances',
        'Photographs': 'Performances',
        'photography': 'performance art',
        'Photography': 'Performance Art',
        'photographic': 'performance',
        
        # Specific phrases
        'timeless portraiture': 'timeless performance',
        'capturing emotion': 'capturing emotion',  # Keep this
        'creating timeless imagery': 'creating timeless performance art',
        
        # Don't break these
        'performance art graph': 'photograph',  # Revert accidental replacements
    }
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        changes = {}
        
        # Apply replacements
        for old, new in replacements.items():
            if old in content:
                count = content.count(old)
                content = content.replace(old, new)
                changes[old] = (new, count)
                print(f"  '{old}' → '{new}' ({count}x)")
        
        # Write back if changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"\n✅ Fixed the-essence-of-timeless-photography.html")
            print(f"Total changes: {sum(c[1] for c in changes.values())}")
        else:
            print("No changes needed")
    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    fix_timeless_article()
