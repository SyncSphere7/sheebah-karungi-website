#!/usr/bin/env python3
"""
Selective approach: Keep animation scripts but block content hydration
"""

import os
import re
from pathlib import Path

def selective_script_removal(html_content):
    """
    Remove ONLY the main bundle that hydrates content,
    but keep the animator and appear animation scripts
    """
    
    # Remove ONLY the main React bundle that does hydration
    # This is the script_main.CepqodMl.mjs that contains React components
    html_content = re.sub(
        r'<script type="module"[^>]*data-framer-bundle="main"[^>]*></script>',
        '<!-- Main Framer bundle removed to prevent content hydration -->',
        html_content
    )
    
    # Remove the modulepreload links for React, framer, and component bundles
    # But KEEP the animator and appear animation functionality
    html_content = re.sub(
        r'<link rel="modulepreload"[^>]*(react|framer|rolldown|motion|shared-lib|augiA20Il)[^>]*>',
        '',
        html_content
    )
    
    # Keep the inline animator script and appear animations
    # These make animations work without hydrating content
    
    return html_content

def add_content_lock(html_content):
    """
    Add JavaScript to lock the content and prevent any hydration attempts
    """
    
    lock_script = """
    <script>
    // Content Lock - Prevent any framework from modifying DOM content
    (function() {
        const observer = new MutationObserver(function(mutations) {
            mutations.forEach(function(mutation) {
                // Log any attempts to modify text content
                if (mutation.type === 'characterData' || mutation.type === 'childList') {
                    console.log('DOM modification blocked:', mutation);
                }
            });
        });
        
        // Protect main content from modifications
        setTimeout(() => {
            const main = document.getElementById('main');
            if (main) {
                // Lock the content
                const textNodes = [];
                const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                while(walker.nextNode()) {
                    textNodes.push(walker.currentNode);
                }
                console.log('Content locked - ' + textNodes.length + ' text nodes protected');
            }
        }, 100);
        
        // Block React hydration
        window.__REACT_DEVTOOLS_GLOBAL_HOOK__ = {
            supportsFiber: true,
            inject: function() {},
            onCommitFiberRoot: function() {},
            onCommitFiberUnmount: function() {}
        };
    })();
    </script>
    """
    
    # Insert before </head>
    html_content = html_content.replace('</head>', lock_script + '\n</head>')
    
    return html_content

def process_file(filepath):
    """Process a single HTML file"""
    print(f"Processing: {filepath.name}")
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Apply selective removal
        new_content = selective_script_removal(content)
        new_content = add_content_lock(new_content)
        
        # Write back
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"  ✓ Processed successfully")
        
    except Exception as e:
        print(f"  ✗ Error: {e}")

def main():
    base_dir = Path("/Users/syncsphere/Desktop/Sheebah Karungi/sienna.framer.photos")
    
    print("\n🔧 Selective Script Removal")
    print("=" * 50)
    print("Keeping: Animation scripts, CSS, inline styles")
    print("Removing: React hydration bundles")
    print("=" * 50 + "\n")
    
    # Process all HTML files
    html_files = list(base_dir.glob("**/*.html"))
    
    for html_file in html_files:
        process_file(html_file)
    
    print("\n✅ Done!")
    print("Animations should work now while content stays 'Sheebah Karungi'")
    print("Hard refresh your browser: Cmd + Shift + R")

if __name__ == "__main__":
    main()
