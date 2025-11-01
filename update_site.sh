#!/bin/bash

# Script to update Sienna site to Sheebah Karungi

# Find all HTML files
find sienna.framer.photos -name "*.html" -type f | while read file; do
    echo "Processing: $file"
    
    # Update meta descriptions and titles
    sed -i '' 's/London-based creator of striking visuals &amp; timeless stories\./Uganda'\''s Queen of Music \&amp; Female Empowerment/g' "$file"
    sed -i '' 's/London-based creator of striking visuals \&amp; timeless stories\./Uganda'\''s Queen of Music \&amp; Female Empowerment/g' "$file"
    
    # Update titles
    sed -i '' 's/<title>Sienna<\/title>/<title>Sheebah Karungi<\/title>/g' "$file"
    sed -i '' 's/<title>About - Sienna<\/title>/<title>About - Sheebah Karungi<\/title>/g' "$file"
    sed -i '' 's/<title>Gallery - Sienna<\/title>/<title>Performances - Sheebah Karungi<\/title>/g' "$file"
    sed -i '' 's/<title>Articles - Sienna<\/title>/<title>News - Sheebah Karungi<\/title>/g' "$file"
    sed -i '' 's/<title>Enquire - Sienna<\/title>/<title>Book Me - Sheebah Karungi<\/title>/g' "$file"
    
    # Update Open Graph titles
    sed -i '' 's/<meta property="og:title" content="Sienna">/<meta property="og:title" content="Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta property="og:title" content="About - Sienna">/<meta property="og:title" content="About - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta property="og:title" content="Gallery - Sienna">/<meta property="og:title" content="Performances - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta property="og:title" content="Articles - Sienna">/<meta property="og:title" content="News - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta property="og:title" content="Enquire - Sienna">/<meta property="og:title" content="Book Me - Sheebah Karungi">/g' "$file"
    
    # Update Twitter titles
    sed -i '' 's/<meta name="twitter:title" content="Sienna">/<meta name="twitter:title" content="Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta name="twitter:title" content="About - Sienna">/<meta name="twitter:title" content="About - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta name="twitter:title" content="Gallery - Sienna">/<meta name="twitter:title" content="Performances - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta name="twitter:title" content="Articles - Sienna">/<meta name="twitter:title" content="News - Sheebah Karungi">/g' "$file"
    sed -i '' 's/<meta name="twitter:title" content="Enquire - Sienna">/<meta name="twitter:title" content="Book Me - Sheebah Karungi">/g' "$file"
    
    # Update navigation menu text
    sed -i '' 's/>Gallery</>Performances</g' "$file"
    sed -i '' 's/>Articles</>News</g' "$file"
    sed -i '' 's/>Enquire</>Book Me</g' "$file"
    
done

echo "Done!"
