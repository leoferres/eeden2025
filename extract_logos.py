#!/usr/bin/env python3
"""
Script to extract individual logos from the combined logos image
"""

from PIL import Image
import os

def extract_logos():
    # Load the combined logos image
    img = Image.open('assets/logos/all-logos.png')
    width, height = img.size
    
    # The logos are arranged horizontally, so we'll divide the width by 6
    logo_width = width // 6
    
    # Logo names in order from left to right
    logo_names = [
        'isi-foundation',
        'pandemic-sciences-institute', 
        'global-research-solutions-center',
        'universidad-del-desarrollo',
        'university-of-oxford',
        'usfq-datahub'
    ]
    
    # Extract each logo
    for i, name in enumerate(logo_names):
        # Calculate the crop box for each logo
        left = i * logo_width
        right = (i + 1) * logo_width
        top = 0
        bottom = height
        
        # Crop the logo
        logo = img.crop((left, top, right, bottom))
        
        # Save the individual logo
        output_path = f'assets/logos/{name}.png'
        logo.save(output_path)
        print(f"Extracted {name} to {output_path}")

if __name__ == "__main__":
    extract_logos()
    print("Logo extraction completed!")

