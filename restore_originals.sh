#!/bin/bash
# Restore original files and apply smart rebrand

echo "🔄 Restoring original files from backup..."

cd "/Users/syncsphere/Desktop/Sheebah Karungi"

# Create a backup of current state
echo "Creating backup of current state..."
cp -r "sienna.framer.photos" "sienna.framer.photos.backup.$(date +%Y%m%d_%H%M%S)"

# Extract originals
echo "Extracting original files..."
cd hts-cache
unzip -o new.zip -d ../restored_original

echo "✅ Original files restored to 'restored_original' folder"
echo ""
echo "Next steps:"
echo "1. Review the restored files"
echo "2. Run the aggressive_rebrand.py on the restored files"
echo "3. Add content protection script"
