#!/usr/bin/env python3
import os
import re
from pathlib import Path

# Social media HTML to inject before closing </body> tag
social_html = '''
<!-- Sheebah Karungi Social Media & Contact -->
<div style="background: #000; color: #fff; padding: 40px 20px; text-align: center; font-family: 'DM Sans', sans-serif;">
    <div style="max-width: 800px; margin: 0 auto;">
        <h3 style="font-size: 24px; margin-bottom: 20px;">Connect with Sheebah Karungi</h3>
        <p style="font-size: 16px; margin-bottom: 30px; color: #a3a3a3;">"Queen Karma—creating her own destiny, inspiring Africa and beyond"</p>
        
        <div style="margin-bottom: 30px;">
            <a href="https://instagram.com/sheebahricherthisyear" target="_blank" rel="noopener" style="color: #fff; text-decoration: none; margin: 0 15px; font-size: 16px;">Instagram</a>
            <a href="https://www.youtube.com/c/SheebahKarungi" target="_blank" rel="noopener" style="color: #fff; text-decoration: none; margin: 0 15px; font-size: 16px;">YouTube</a>
            <a href="https://www.tiktok.com/@sheebahricherthisyear" target="_blank" rel="noopener" style="color: #fff; text-decoration: none; margin: 0 15px; font-size: 16px;">TikTok</a>
        </div>
        
        <p style="font-size: 14px; color: #a3a3a3; margin-bottom: 10px;">For partnerships and bookings:</p>
        <p style="font-size: 16px; margin-bottom: 30px;"><a href="mailto:team@sheebahkarungi.com" style="color: #fff; text-decoration: underline;">team@sheebahkarungi.com</a></p>
        
        <p style="font-size: 12px; color: #666; margin-top: 40px;">© 2025 Sheebah Karungi. All rights reserved.</p>
    </div>
</div>
'''

# Find main pages to add footer
main_pages = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
    "sienna.framer.photos/enquire.html",
    "sienna.framer.photos/articles.html",
    "sienna.framer.photos/gallery/grid.html",
    "sienna.framer.photos/gallery/list.html",
]

print(f"Adding social media footer to pages...")

for file_path in main_pages:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} - not found")
        continue
        
    print(f"Processing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if social footer already exists
        if "Connect with Sheebah Karungi" in content:
            print(f"  Social footer already exists, skipping")
            continue
        
        # Add social footer before </body>
        content = content.replace('</body>', social_html + '\n</body>')
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✓ Added social footer")
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

print("Done!")
