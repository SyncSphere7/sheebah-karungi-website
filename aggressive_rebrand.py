#!/usr/bin/env python3
"""
AGGRESSIVE REBRANDING SCRIPT
Transforms all Sienna photography content to Sheebah Karungi brand
Works with minified HTML while preserving all CSS, animations, and effects
"""

import os
import re
from pathlib import Path

# Comprehensive replacements - ALL instances
replacements = [
    # ===== MAIN BRAND NAME =====
    (">Sienna<", ">Sheebah Karungi<"),
    ("SIENNA", "SHEEBAH KARUNGI"),
    ("Sienna", "Sheebah Karungi"),
    
    # ===== LOGO ALT TEXT =====
    ('alt="Sienna logo"', 'alt="Sheebah Karungi logo"'),
    ('data-framer-name="Sienna"', 'data-framer-name="Sheebah Karungi"'),
    
    # ===== IMAGE ALT TEXT =====
    ('alt="Sienna portrait"', 'alt="Sheebah Karungi portrait"'),
    ('alt="Sienna minimal portrait"', 'alt="Sheebah Karungi portrait"'),
    ('alt="Sienna aesthetic portrait"', 'alt="Sheebah Karungi portrait"'),
    ('alt="Sienna wearing hat"', 'alt="Sheebah Karungi portrait"'),
    
    # ===== NAVIGATION =====
    (">Gallery<", ">Performances<"),
    (">Articles<", ">News<"),
    (">Enquire<", ">Book Me<"),
    
    # ===== PROFESSION CHANGES =====
    ("photographer", "musician"),
    ("Photographer", "Musician"),
    ("PHOTOGRAPHER", "MUSICIAN"),
    ("photography", "music"),
    ("Photography", "Music"),
    ("PHOTOGRAPHY", "MUSIC"),
    
    # ===== LOCATION =====
    ("London-based", "Uganda-based"),
    ("London", "Uganda"),
    ("Based in the heart of London", "Based in Uganda"),
    
    # ===== DESCRIPTIONS =====
    ("creator of striking visuals &amp; timeless stories", "Queen of Music &amp; Female Empowerment - Queen Karma"),
    ("creator of striking visuals & timeless stories", "Queen of Music & Female Empowerment - Queen Karma"),
    ("visual storyteller", "music icon"),
    ("Visual Storyteller", "Music Icon"),
    
    # ===== WORK TYPE =====
    ("captivating images", "electrifying performances"),
    ("captivating visuals", "powerful music"),
    ("striking visuals", "inspiring music"),
    ("timeless masterpieces", "timeless performances"),
    
    # ===== SERVICES =====
    ("craft captivating visuals", "create music and experiences"),
    ("iconic cityscapes to intimate portraits", "electrifying shows to chart-topping hits"),
    ("for brands, editorials, or personal projects", "for my fans, brands, and entertainment"),
    
    # ===== ABOUT CONTENT =====
    ("passionate photographer and visual storyteller, crafting captivating images that blend artistry with authenticity", "multi-award-winning musician, entrepreneur, and performer. My journey is made of bold creativity, unstoppable passion, and inspired storytelling"),
    
    ("I transform everyday scenes into timeless masterpieces. Whether it's for brands, editorials, or personal projects, I aim to deliver visuals that leave a lasting impression", "From electrifying shows to chart-topping hits, every project I take on reflects my mission to inspire, elevate, and celebrate African excellence"),
    
    ("My passion is to craft captivating visuals that tell authentic stories, preserving life's most precious moments through the lens of my camera", "My passion is to create music and experiences that inspire, empower, and celebrate African excellence. Every performance, every song, every business venture is a testament to the power of determination and creativity"),
    
    ("Step into my world, where every frame is a masterpiece, and your unique journey becomes the heart of my art", "Step into my world, where every beat tells a story, every performance ignites passion, and every collaboration creates magic. Together, we can achieve greatness"),
    
    # ===== HEADINGS =====
    ("More Than a Photographer, An Artist at Heart", "More Than a Musician, A Queen at Heart"),
    ("Focus &amp; Inspire: Stories Beyond the Frame", "Focus &amp; Inspire: Stories Beyond the Stage"),
    ("Focus & Inspire: Stories Beyond the Frame", "Focus & Inspire: Stories Beyond the Stage"),
    
    # ===== BUTTONS & CTA =====
    ("Let's talk", "Book Sheebah"),
    ("Let&#x27;s talk", "Book Sheebah"),
    ("About Me", "About Sheebah"),
    ("available for work", "available for bookings"),
    ("Available for work", "Available for bookings"),
    
    # ===== TESTIMONIALS =====
    ("She captured the most candid and emotional moments during our wedding, making us relive the magic every time we look at the photos", "Her performances are electrifying and full of energy. Every show is unforgettable and leaves you wanting more"),
    
    ("Her talent, professionalism, and passion shine through in every frame", "Her talent, professionalism, and passion shine through in every performance"),
    
    ("turn fleeting moments into timeless masterpieces", "turn every performance into a timeless experience"),
    
    ("Her attention to detail and artistic vision are unmatched", "Her stage presence and artistic vision are unmatched"),
    
    ("Every photograph she captured for us was not just a picture—it was a story", "Every song she performs is not just music—it's a story"),
    
    ("She made me feel completely at ease, and the portraits she created were beyond anything I could have imagined", "She made me feel completely inspired, and the music she creates is beyond anything I could have imagined"),
    
    ("Her work is pure magic—elegant, soulful, and breathtaking", "Her performances are pure magic—powerful, soulful, and breathtaking"),
    
    # ===== TESTIMONIAL AUTHORS =====
    ("Newlyweds", "Music Fan"),
    ("Event Organizer", "Concert Promoter"),
    ("Fashion Blogger", "Entertainment Journalist"),
    
    # ===== REMAINING PHRASES =====
    ("the photos", "the performances"),
    ("the frames", "the moments"),
    ("through the lens", "through music"),
    ("camera", "voice"),
    ("shoot", "performance"),
    ("portfolio", "discography"),
    
    # ===== FOOTER/COPYRIGHT =====
    ("© 2025. Sienna rights reserved.", "© 2025 Sheebah Karungi. All rights reserved."),
    ("©2025. Sienna rights reserved.", "© 2025 Sheebah Karungi. All rights reserved."),
    
    # ===== TAGLINES =====
    ("Every moment holds a story waiting to be captured", "Every performance is a chance to inspire and empower"),
    
    # ===== CATEGORIES =====
    ("Cyberpunk Photography", "Stage Performances"),
    ("Portrait Photography", "Live Performances"),
    ("Studio Photography", "Studio Sessions"),
    ("Editorial Photography", "Music Videos"),
    ("Wedding Photography", "Event Performances"),
]

def process_file(file_path):
    """Process a single HTML file with all replacements"""
    try:
        print(f"\n📝 Processing: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        changes_made = 0
        
        # Apply all replacements
        for old, new in replacements:
            if old in content:
                count = content.count(old)
                content = content.replace(old, new)
                changes_made += count
                if count > 0:
                    print(f"  ✓ Replaced '{old[:50]}...' ({count} times)")
        
        # Only write if changes were made
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  ✅ Successfully updated with {changes_made} changes")
        else:
            print(f"  ⏭️  No changes needed")
            
        return changes_made
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return 0

def main():
    """Main execution function"""
    print("=" * 80)
    print("🚀 AGGRESSIVE REBRANDING: Sienna → Sheebah Karungi")
    print("=" * 80)
    print("\n⚡ This will update ALL content while preserving:")
    print("  • All CSS styles and animations")
    print("  • All 3D effects and transitions")
    print("  • All hover effects")
    print("  • All JavaScript functionality")
    print("  • All layout and structure")
    print("\n" + "=" * 80)
    
    # Find all HTML files
    base_path = Path("sienna.framer.photos")
    html_files = list(base_path.rglob("*.html"))
    
    print(f"\n📊 Found {len(html_files)} HTML files to process\n")
    
    total_changes = 0
    processed_files = 0
    
    for file_path in sorted(html_files):
        changes = process_file(file_path)
        if changes > 0:
            processed_files += 1
            total_changes += changes
    
    print("\n" + "=" * 80)
    print(f"✅ REBRANDING COMPLETE!")
    print("=" * 80)
    print(f"📊 Statistics:")
    print(f"  • Files processed: {processed_files}/{len(html_files)}")
    print(f"  • Total changes made: {total_changes}")
    print(f"\n🌐 View your site at: http://localhost:8000")
    print("=" * 80)

if __name__ == "__main__":
    main()
