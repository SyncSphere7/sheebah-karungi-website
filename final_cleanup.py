#!/usr/bin/env python3
import os

def final_cleanup():
    """Final comprehensive cleanup of all photography references"""
    
    replacements = {
        # Remaining photograph references
        'photograph': 'performance',
        'Photograph': 'Performance',  
        'photograph.': 'performance.',
        'photograph is': 'performance is',
        'photograph can': 'performance can',
        'photograph captures': 'performance captures',
        'photograph feels': 'performance feels',
        'photograph,': 'performance,',
        
        # Don't break "photoperformance" that was already fixed
        'photoperformance': 'TEMP_PHOTO_PERFORMANCE',
    }
    
    # Revert temp placeholders
    reversions = {
        'TEMP_PHOTO_PERFORMANCE': 'performance',
    }
    
    base_dir = 'sienna.framer.photos'
    files_modified = []
    total_replacements = 0
    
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
                            if count > 0:
                                print(f"  {file}: '{old}' → '{new}' ({count}x)")
                    
                    # Revert temp placeholders
                    for old, new in reversions.items():
                        content = content.replace(old, new)
                    
                    # Write back if changed
                    if content != original_content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(content)
                        if file not in files_modified:
                            files_modified.append(file)
                        total_replacements += file_changes
                
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
    
    print(f"\n✅ Final cleanup: {len(files_modified)} files with {total_replacements} replacements")
    if files_modified:
        print(f"Files modified: {', '.join(files_modified)}")

if __name__ == '__main__':
    final_cleanup()
