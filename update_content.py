#!/usr/bin/env python3
import os
import re
from pathlib import Path

# Define content replacements
content_replacements = [
    # Hero/intro paragraph
    ("Based in the heart of London, I am passionate photographer and visual storyteller, crafting captivating images that blend artistry with authenticity. From iconic cityscapes to intimate portraits, our work is a reflection of bold creativity and attention to detail. With a flair for capturing moments that speak volumes.",
     "I am Sheebah Karungi—multi-award-winning musician, entrepreneur, and performer. My journey is made of bold creativity, unstoppable passion, and inspired storytelling that reignites Uganda's music, fashion, and business spirit. From electrifying shows to chart-topping hits, every project I take on reflects my mission to inspire, elevate, and celebrate African excellence."),
    
    # Second paragraph
    ("I transform everyday scenes into timeless masterpieces. Whether it's for brands, editorials, or personal projects, I aim to deliver visuals that leave a lasting impression.",
     "I believe in using my voice and vision to empower women, transform brands, and entertain the world with authenticity. Each moment on stage, in business, or in the community is a chance to create lasting impact. I am here to awaken, uplift, and empower my fans and every partner I work with."),
    
    # About section text
    ("My passion is to craft captivating visuals that tell authentic stories, preserving life's most precious moments through the lens of my camera.",
     "My passion is to create music and experiences that inspire, empower, and celebrate African excellence. Every performance, every song, every business venture is a testament to the power of determination and creativity."),
    
    ("Step into my world, where every frame is a masterpiece, and your unique journey becomes the heart of my art.",
     "Step into my world, where every beat tells a story, every performance ignites passion, and every collaboration creates magic. Together, we can achieve greatness."),
    
    # Button text
    ("Let's talk", "Book Sheebah"),
    ("About Me", "About Sheebah"),
    
    # Available for work status
    ("available for work", "available for bookings"),
]

# Find main pages
main_pages = [
    "sienna.framer.photos/index.html",
    "sienna.framer.photos/index3990.html",
    "sienna.framer.photos/about.html",
]

print(f"Updating content in main pages...")

for file_path in main_pages:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} - not found")
        continue
        
    print(f"Processing: {file_path}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Apply all replacements
        for old, new in content_replacements:
            content = content.replace(old, new)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

print("Done!")
