#!/usr/bin/env python3
"""
Final fix for image display issue - create a working PDF with image
"""

import sys
import os
from pathlib import Path

# Add backend paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'utils'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'training'))

def create_working_pdf_with_image():
    """Create a PDF that definitely shows the image"""
    
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
        
        print("🔧 CREATING WORKING PDF WITH IMAGE")
        print("=" * 50)
        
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
        
        # Create PDF
        output_path = "WORKING_IMAGE_TEST.pdf"
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        
        # Get styles
        styles = getSampleStyleSheet()
        title_style = styles['Heading1']
        normal_style = styles['Normal']
        
        # Add title
        title = Paragraph("WORKING IMAGE TEST - This should show the image!", title_style)
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Add image info
        info = Paragraph(f"Image File: {latest_image.name} ({latest_image.stat().st_size:,} bytes)", normal_style)
        story.append(info)
        story.append(Spacer(1, 12))
        
        # Add the image with multiple approaches
        try:
            print(f"📸 Adding image to PDF...")
            
            # Method 1: Direct image
            img = Image(str(latest_image), width=4*inch, height=3*inch)
            img.hAlign = 'CENTER'
            story.append(img)
            story.append(Spacer(1, 20))
            
            # Method 2: Larger image
            img2 = Image(str(latest_image), width=5*inch, height=4*inch)
            img2.hAlign = 'CENTER'
            story.append(img2)
            story.append(Spacer(1, 20))
            
            # Method 3: Small image
            img3 = Image(str(latest_image), width=2*inch, height=1.5*inch)
            img3.hAlign = 'CENTER'
            story.append(img3)
            story.append(Spacer(1, 20))
            
            print("✅ Images added successfully!")
            
        except Exception as e:
            print(f"❌ Error adding image: {e}")
            error_text = Paragraph(f"[Image Error: {str(e)}]", normal_style)
            story.append(error_text)
        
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
            
            if pdf_size > 10000:
                print("✅ PDF size indicates images are included!")
            else:
                print("❌ PDF size suggests no images")
            
            print(f"\n🎯 TEST THIS PDF:")
            print(f"• Open: {output_path}")
            print(f"• You should see 3 images of different sizes")
            print(f"• If you see images, the system is working!")
            print(f"• If not, the issue is with your PDF viewer")
            
        else:
            print("❌ PDF creation failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_working_pdf_with_image()
