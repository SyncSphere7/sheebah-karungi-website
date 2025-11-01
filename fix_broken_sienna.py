#!/usr/bin/env python3
"""
Fix all remaining broken instances of Sienna, SieNna, sienna studio, etc.
"""

import os
import re

def fix_broken_references(directory):
    """Fix all broken Sienna references"""
    
    html_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.html'):
                html_files.append(os.path.join(root, file))
    
    print(f"Found {len(html_files)} HTML files\n")
    
    fixes_made = 0
    
    for file_path in html_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            file_fixes = 0
            
            # Fix "SieNna" (mixed case) - appears in author sections
            if 'SieNna' in content:
                content = content.replace('SieNna', 'Sheebah Karungi')
                file_fixes += content.count('Sheebah Karungi') - original_content.count('Sheebah Karungi')
                print(f"  Fixed 'SieNna' → 'Sheebah Karungi' in {os.path.basename(file_path)}")
            
            # Fix "Founder of sienna studio"
            patterns_to_fix = [
                ('Founder of sienna studio', 'Ugandan Music Icon'),
                ('founder of sienna studio', 'Ugandan Music Icon'),
                ('Founder of Sienna Studio', 'Ugandan Music Icon'),
            ]
            
            for old, new in patterns_to_fix:
                if old in content:
                    content = content.replace(old, new)
                    file_fixes += 1
                    print(f"  Fixed '{old}' → '{new}' in {os.path.basename(file_path)}")
            
            # Fix template marketplace URLs (keep them as is but note them)
            if 'siennaa' in content:
                print(f"  ⚠️  Found template URL 'siennaa' in {os.path.basename(file_path)} (marketplace link - safe to keep)")
            
            # Fix URLs in canonical/meta tags - but preserve the URL structure
            # These are HTTrack comments and meta tags - we'll leave them as they indicate source
            
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                fixes_made += 1
                print(f"✓ Updated {os.path.basename(file_path)} - {file_fixes} fixes\n")
                
        except Exception as e:
            print(f"✗ Error processing {file_path}: {e}\n")
    
    print(f"\n{'='*60}")
    print(f"Total files updated: {fixes_made}")
    print(f"{'='*60}")
    
    # Summary of what we fixed
    print("\n📋 Summary of fixes:")
    print("  ✓ SieNna → Sheebah Karungi")
    print("  ✓ Founder of sienna studio → Ugandan Music Icon")
    print("\n📝 Notes:")
    print("  • HTTrack comments kept as-is (show original source)")
    print("  • Template marketplace URLs kept (external links)")
    print("  • Canonical/meta URLs kept (for SEO/reference)")

if __name__ == "__main__":
    directory = "sienna.framer.photos"
    
    if os.path.exists(directory):
        fix_broken_references(directory)
    else:
        print(f"Directory {directory} not found")
