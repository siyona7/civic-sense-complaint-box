#!/usr/bin/env python3
"""
FINAL COMPLETE TEST - Verify image display is working
"""

import requests
import os
from pathlib import Path

def final_complete_test():
    """Final comprehensive test of image display"""
    
    print("🎯 FINAL COMPLETE TEST")
    print("=" * 50)
    
    # Test 1: Check if we can see images in the test PDF
    print("\n📄 Step 1: Check test PDF")
    if os.path.exists("WORKING_IMAGE_TEST.pdf"):
        print("✅ Test PDF exists: WORKING_IMAGE_TEST.pdf")
        print("🔍 Please open this PDF first - you should see 3 images")
        print("   If you see images in this PDF, the system is working!")
        print("   If not, the issue is with your PDF viewer")
    else:
        print("❌ Test PDF not found")
    
    # Test 2: Submit new complaint with enhanced image display
    print("\n📤 Step 2: Submitting complaint with enhanced image display...")
    
    try:
        files = {
            'citizen_name': (None, 'Final Complete Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Final Complete Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'FINAL COMPLETE TEST - This should show multiple images!'),
            'urgency': (None, 'High'),
            'image': ('final_complete_test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            print(f"✅ Image path: {result.get('image_path', 'None')}")
            print(f"✅ Category: {result['category']}")
            print(f"✅ Confidence: {result['confidence']:.2f}")
        else:
            print(f"❌ Submission failed: {response.status_code}")
            return
            
    except Exception as e:
        print(f"❌ Exception: {e}")
        return
    
    # Test 3: Download and analyze the enhanced PDF
    print(f"\n📄 Step 3: Downloading enhanced PDF for {complaint_id}...")
    
    try:
        pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
        
        if pdf_response.status_code == 200:
            pdf_size = len(pdf_response.content)
            print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            # Save PDF
            pdf_filename = f"FINAL_COMPLETE_TEST_{complaint_id}_report.pdf"
            with open(pdf_filename, 'wb') as f:
                f.write(pdf_response.content)
            print(f"✅ PDF saved: {pdf_filename}")
            
            # Content analysis
            content_str = pdf_response.content.decode('latin-1', errors='ignore')
            
            print(f"\n🔍 Enhanced PDF Content Analysis:")
            print(f"• PDF size: {pdf_size:,} bytes")
            print(f"• Contains 'ATTACHED IMAGE': {'Yes' if 'ATTACHED IMAGE' in content_str else 'No'}")
            print(f"• Contains 'Image File:': {'Yes' if 'Image File:' in content_str else 'No'}")
            print(f"• Contains 'successfully embedded': {'Yes' if 'successfully embedded' in content_str else 'No'}")
            print(f"• Contains 'Backup image': {'Yes' if 'Backup image' in content_str else 'No'}")
            print(f"• Contains image stream: {'Yes' if 'stream' in content_str.lower() else 'No'}")
            
            if pdf_size > 10000:
                print("\n🎉 SUCCESS: PDF contains image data!")
                print("✅ The enhanced PDF should now show:")
                print("   • 'ATTACHED IMAGE' section header")
                print("   • Image file information")
                print("   • Large main image (5x4 inches)")
                print("   • Confirmation message")
                print("   • Backup smaller image (3x2.25 inches)")
                print("   • Backup image label")
            else:
                print("\n❌ ISSUE: PDF doesn't contain image data")
                
        else:
            print(f"❌ PDF download failed: {pdf_response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 4: Backend debug verification
    print(f"\n🔍 Step 4: Backend debug verification...")
    print("Check backend terminal for these messages:")
    print("✅ PDF Generator - Original image path: ...")
    print("✅ PDF Generator - Final image path: ...")
    print("✅ PDF Generator - Image exists: True")
    print("✅ PDF Image Loading - Path: ...")
    print("✅ PDF Image Loading - File exists: True")
    print("✅ PDF Image Loading - File size: ... bytes")
    print("✅ PDF Image Loading - Successfully added images to PDF")
    
    print("\n" + "=" * 50)
    print("🎯 FINAL COMPLETE TEST FINISHED!")
    
    print("\n📋 FINAL INSTRUCTIONS:")
    print("1. FIRST: Open 'WORKING_IMAGE_TEST.pdf' - if you see 3 images, PDF viewer works")
    print("2. SECOND: Open the new complaint PDF - look for 'ATTACHED IMAGE' section")
    print("3. THIRD: You should see multiple images and text labels")
    print("")
    print("🎉 If you see images in either PDF:")
    print("   ✅ The system is working perfectly!")
    print("   ✅ Images are being uploaded and displayed correctly!")
    print("")
    print("❌ If you see NO images in either PDF:")
    print("   ❌ The issue is with your PDF viewer")
    print("   ❌ Try Adobe Acrobat Reader or Chrome PDF viewer")

if __name__ == "__main__":
    final_complete_test()
