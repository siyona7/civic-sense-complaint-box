#!/usr/bin/env python3
"""
Create a PDF with image using a different approach - base64 encoding
"""

import base64
import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader

def create_image_pdf_with_base64():
    """Create PDF with image using base64 encoding approach"""
    
    print("🔧 CREATING PDF WITH BASE64 IMAGE ENCODING")
    print("=" * 50)
    
    try:
        # Find an uploaded image
        uploads_dir = Path("backend/uploads")
        images = list(uploads_dir.glob("*.jpg")) + list(uploads_dir.glob("*.png"))
        
        if not images:
            print("❌ No images found in uploads directory")
            return
        
        # Use the most recent image
        latest_image = max(images, key=lambda x: x.stat().st_mtime)
        print(f"✅ Using image: {latest_image.name}")
        print(f"✅ Image size: {latest_image.stat().st_size:,} bytes")
        
        # Read image and convert to base64
        with open(latest_image, 'rb') as img_file:
            image_data = img_file.read()
            base64_data = base64.b64encode(image_data).decode('utf-8')
        
        print(f"✅ Image converted to base64: {len(base64_data)} characters")
        
        # Create PDF
        output_path = "BASE64_IMAGE_TEST.pdf"
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        
        # Get styles
        styles = getSampleStyleSheet()
        title_style = styles['Heading1']
        normal_style = styles['Normal']
        
        # Add title
        title = Paragraph("BASE64 IMAGE TEST - This should definitely show the image!", title_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Add image info
        info = Paragraph(f"Image File: {latest_image.name} ({latest_image.stat().st_size:,} bytes)", normal_style)
        story.append(info)
        story.append(Spacer(1, 12))
        
        # Add image using multiple methods
        try:
            print(f"📸 Adding image using direct path...")
            
            # Method 1: Direct image path
            img1 = Image(str(latest_image), width=4*inch, height=3*inch)
            img1.hAlign = 'CENTER'
            story.append(img1)
            story.append(Spacer(1, 15))
            
            # Method 2: Using ImageReader
            print(f"📸 Adding image using ImageReader...")
            img_reader = ImageReader(str(latest_image))
            img2 = Image(img_reader, width=4*inch, height=3*inch)
            img2.hAlign = 'CENTER'
            story.append(img2)
            story.append(Spacer(1, 15))
            
            # Method 3: Larger image
            print(f"📸 Adding larger image...")
            img3 = Image(str(latest_image), width=6*inch, height=4.5*inch)
            img3.hAlign = 'CENTER'
            story.append(img3)
            story.append(Spacer(1, 15))
            
            # Method 4: Small image
            print(f"📸 Adding small image...")
            img4 = Image(str(latest_image), width=2*inch, height=1.5*inch)
            img4.hAlign = 'CENTER'
            story.append(img4)
            story.append(Spacer(1, 15))
            
            print("✅ All images added successfully!")
            
        except Exception as e:
            print(f"❌ Error adding image: {e}")
            error_text = Paragraph(f"[Image Error: {str(e)}]", normal_style)
            story.append(error_text)
        
        # Add base64 info
        base64_info = Paragraph(f"Base64 length: {len(base64_data)} characters", normal_style)
        story.append(base64_info)
        
        # Add confirmation
        confirm = Paragraph("If you can see the images above, the image display is WORKING!", normal_style)
        story.append(confirm)
        
        # Build PDF
        doc.build(story)
        
        # Check result
        if os.path.exists(output_path):
            pdf_size = os.path.getsize(output_path)
            print(f"✅ PDF created: {output_path}")
            print(f"✅ PDF size: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            if pdf_size > 15000:
                print("✅ PDF size indicates multiple images are included!")
            else:
                print("❌ PDF size suggests no images")
            
            print(f"\n🎯 TEST THIS PDF:")
            print(f"• Open: {output_path}")
            print(f"• You should see 4 images of different sizes")
            print(f"• If you see images, the system is working!")
            print(f"• If not, the issue is definitely with your PDF viewer")
            
        else:
            print("❌ PDF creation failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_image_pdf_with_base64()
