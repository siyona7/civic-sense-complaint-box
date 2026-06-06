#!/usr/bin/env python3
"""
Debug image display issue in PDF reports
"""

import requests
import os
from pathlib import Path

def debug_image_issue():
    """Debug why images are not showing in PDF"""
    
    print("🔍 DEBUGGING IMAGE DISPLAY ISSUE")
    print("=" * 50)
    
    # Step 1: Submit complaint with image
    print("\n📤 Step 1: Submitting complaint with image...")
    
    try:
        files = {
            'citizen_name': (None, 'Debug User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Debug Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Debug complaint with image upload'),
            'urgency': (None, 'High'),
            'image': ('debug_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            print(f"✅ Image path in response: {result.get('image_path', 'None')}")
        else:
            print(f"❌ Submission failed: {response.status_code}")
            print(f"❌ Error: {response.text}")
            return
            
    except Exception as e:
        print(f"❌ Exception: {e}")
        return
    
    # Step 2: Check backend debug output
    print("\n🔍 Step 2: Checking backend debug output...")
    print("Look for these messages in backend terminal:")
    print("- PDF Generator - Original image path: ...")
    print("- PDF Generator - Final image path: ...")
    print("- PDF Generator - Image exists: True/False")
    print("- PDF Image Loading - Path: ...")
    print("- PDF Image Loading - File exists: True/False")
    print("- PDF Image Loading - File size: ... bytes")
    print("- PDF Image Loading - Successfully added image to PDF")
    
    # Step 3: Download and analyze PDF
    print(f"\n📄 Step 3: Downloading PDF for analysis...")
    
    try:
        pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
        
        if pdf_response.status_code == 200:
            pdf_size = len(pdf_response.content)
            print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            # Save PDF for manual inspection
            with open(f'debug_{complaint_id}_report.pdf', 'wb') as f:
                f.write(pdf_response.content)
            print(f"✅ PDF saved as: debug_{complaint_id}_report.pdf")
            
            if pdf_size > 10000:
                print("✅ PDF size suggests image is included (>10KB)")
            else:
                print("❌ PDF size suggests image is NOT included (<10KB)")
                
        else:
            print(f"❌ PDF download failed: {pdf_response.status_code}")
            
    except Exception as e:
        print(f"❌ PDF download exception: {e}")
    
    # Step 4: Check file system
    print(f"\n📁 Step 4: Checking file system...")
    
    # Check uploads directory
    uploads_dir = Path("backend/uploads")
    if uploads_dir.exists():
        images = list(uploads_dir.glob("*.jpg")) + list(uploads_dir.glob("*.png"))
        print(f"✅ Images in uploads: {len(images)}")
        
        # Find our uploaded image
        debug_images = [img for img in images if complaint_id in img.name]
        if debug_images:
            for img in debug_images:
                size = img.stat().st_size
                print(f"✅ Found: {img.name} ({size:,} bytes)")
        else:
            print("❌ Debug image not found in uploads")
    
    # Check reports directory
    reports_dir = Path("backend/reports")
    if reports_dir.exists():
        pdfs = list(reports_dir.glob(f"{complaint_id}_report.pdf"))
        if pdfs:
            pdf_path = pdfs[0]
            pdf_size = pdf_path.stat().st_size
            print(f"✅ PDF in reports: {pdf_path.name} ({pdf_size:,} bytes)")
        else:
            print("❌ PDF not found in reports directory")
    
    print("\n" + "=" * 50)
    print("🎯 DEBUGGING COMPLETE!")
    print("\n📋 NEXT STEPS:")
    print("1. Check backend terminal for debug messages")
    print("2. Open the downloaded PDF manually")
    print("3. Look for 'ATTACHED IMAGE' section")
    print("4. Verify if image is visible or shows error")

if __name__ == "__main__":
    debug_image_issue()
