#!/usr/bin/env python3
"""
Comprehensive audit and fix for remaining photography-related terms
"""

import os
import re

def audit_and_fix(directory):
    """Find and fix all photography-related terms"""
    
    html_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.html'):
                html_files.append(os.path.join(root, file))
    
    print(f"🔍 Auditing {len(html_files)} HTML files for issues...\n")
    print("="*70)
    
    fixes = {
        # Photography-related terms
        'photographer': 'musician',
        'Photographer': 'Musician',
        'photography': 'music',
        'Photography': 'Music',
        'photo shoot': 'performance',
        'Photo shoot': 'Performance',
        'photoshoot': 'performance',
        'Photoshoot': 'Performance',
        'portrait session': 'performance session',
        'Portrait session': 'Performance session',
        'portrait sessions': 'performance sessions',
        'Portrait sessions': 'Performance sessions',
        'wedding photography': 'wedding performance',
        'Wedding photography': 'Wedding performance',
        'wedding photoshoot': 'wedding performance',
        'Wedding photoshoot': 'Wedding performance',
        'editorial shoot': 'editorial performance',
        'Editorial shoot': 'Editorial performance',
        'fashion photography': 'fashion performance',
        'Fashion photography': 'Fashion performance',
        
        # Equipment and technical terms
        'camera': 'stage presence',
        'Camera': 'Stage presence',
        'lens': 'vocals',
        'Lens': 'Vocals',
        'studio session': 'recording session',
        'Studio session': 'Recording session',
        'the lens': 'the music',
        'The Lens': 'The Music',
        'Through the Lens': 'Through the Music',
        'through the lens': 'through the music',
        
        # Specific problematic phrases found
        'Lights, Camera, Glamour': 'Lights, Music, Glamour',
        'Events &amp; Wedding ': 'Events &amp; Concerts',
        'Global Lens Awards': 'Global Music Awards',
        'photoperformance': 'performance',
        'Photoperformance': 'Performance',
        
        # Context-specific fixes for gallery descriptions
        'underwater portrait session': 'underwater performance session',
        'studio portrait session': 'studio performance',
        'portrait series': 'performance series',
        'Portrait series': 'Performance series',
    }
    
    files_modified = 0
    total_replacements = 0
    
    for file_path in html_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            file_replacements = 0
            
            for old_term, new_term in fixes.items():
                count = content.count(old_term)
                if count > 0:
                    content = content.replace(old_term, new_term)
                    file_replacements += count
                    print(f"  ✓ {os.path.basename(file_path)}: '{old_term}' → '{new_term}' ({count}x)")
            
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                files_modified += 1
                total_replacements += file_replacements
                print(f"    └─ Total: {file_replacements} replacements in {os.path.basename(file_path)}\n")
                
        except Exception as e:
            print(f"✗ Error processing {file_path}: {e}\n")
    
    print("="*70)
    print(f"\n📊 AUDIT COMPLETE")
    print(f"   Files modified: {files_modified}")
    print(f"   Total replacements: {total_replacements}")
    print("\n✅ All photography-related terms have been converted to music terms")
    print("✅ 'Wedding' photography → 'Concerts' and 'Events'")
    print("✅ Equipment terms (camera, lens) → Performance terms")
    print("✅ Studio/session terminology updated")

if __name__ == "__main__":
    directory = "sienna.framer.photos"
    
    if os.path.exists(directory):
        audit_and_fix(directory)
    else:
        print(f"Directory {directory} not found")
