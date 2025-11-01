#!/usr/bin/env python3
import os
from pathlib import Path

# COMPLETE content replacements
all_replacements = [
    # About page heading
    ("More Than a Photographer, An Artist at Heart", "More Than a Musician, A Queen at Heart"),
    
    # Testimonials - full text replacements
    ("She captured the most candid and emotional moments during our wedding, making us relive the magic every time we look at the photos", "Her performances are electrifying and full of energy. Every show is unforgettable and leaves you wanting more"),
    ("Her talent, professionalism, and passion shine through in every frame", "Her talent, professionalism, and passion shine through in every performance"),
    
    ("turn fleeting moments into timeless masterpieces", "turn every performance into a timeless experience"),
    ("Her attention to detail and artistic vision are unmatched", "Her stage presence and artistic vision are unmatched"),
    ("Every photograph she captured for us was not just a picture—it was a story", "Every song she performs is not just music—it's a story"),
    
    ("She made me feel completely at ease, and the portraits she created were beyond anything I could have imagined", "She made me feel completely inspired, and the music she creates is beyond anything I could have imagined"),
    ("Her work is pure magic—elegant, soulful, and breathtaking", "Her performances are pure magic—powerful, soulful, and breathtaking"),
    
    # Testimonial author titles
    ("Newlyweds", "Music Fan"),
    ("Event Organizer", "Concert Promoter"),
    ("Fashion Blogger", "Entertainment Journalist"),
    
    # Articles section heading
    ("Focus & Inspire: Stories Beyond the Frame", "Focus & Inspire: Stories Beyond the Stage"),
    
    # Any remaining "photos" references
    ("the photos", "the performances"),
    ("our wedding", "her concerts"),
]

# All main pages
pages_to_update = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
    "sienna.framer.photos/enquire.html",
    "sienna.framer.photos/articles.html",
]

print("Applying COMPLETE content update...")

for file_path in pages_to_update:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} - not found")
        continue
        
    print(f"\nProcessing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        changes_made = 0
        for old, new in all_replacements:
            if old in content:
                content = content.replace(old, new)
                print(f"  ✓ {old[:60]}...")
                changes_made += 1
        
        if changes_made > 0:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  Total: {changes_made} changes")
        else:
            print(f"  No changes needed")
            
    except Exception as e:
        print(f"  ✗ Error: {e}")

print("\n✅ Complete update finished!")
