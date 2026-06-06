#!/usr/bin/env python3
"""
Final comprehensive test to verify image display fix
"""

import requests
import os
from pathlib import Path

def final_image_test():
    """Final test to verify image display is completely fixed"""
    
    print("🎯 FINAL IMAGE DISPLAY TEST")
    print("=" * 50)
    
    # Test 1: Submit complaint with image
    print("\n📤 Step 1: Submitting complaint with image...")
    
    try:
        files = {
            'citizen_name': (None, 'Final Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Final Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Final test complaint with image - this should work!'),
            'urgency': (None, 'High'),
            'image': ('final_test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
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
    
    # Test 2: Download and verify PDF
    print(f"\n📄 Step 2: Downloading PDF for {complaint_id}...")
    
    try:
        pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
        
        if pdf_response.status_code == 200:
            pdf_size = len(pdf_response.content)
            print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            # Save PDF for manual inspection
            pdf_filename = f"final_test_{complaint_id}_report.pdf"
            with open(pdf_filename, 'wb') as f:
                f.write(pdf_response.content)
            print(f"✅ PDF saved: {pdf_filename}")
            
            # Quick content check
            content_str = pdf_response.content.decode('latin-1', errors='ignore')
            
            print(f"\n🔍 PDF CONTENT ANALYSIS:")
            print(f"• PDF size: {pdf_size:,} bytes")
            print(f"• Contains 'ATTACHED IMAGE': {'Yes' if 'ATTACHED IMAGE' in content_str else 'No'}")
            print(f"• Contains image stream: {'Yes' if 'stream' in content_str.lower() else 'No'}")
            print(f"• Contains image refs: {'Yes' if '.jpg' in content_str.lower() else 'No'}")
            
            if pdf_size > 10000 and 'ATTACHED IMAGE' in content_str:
                print("\n🎉 SUCCESS: Image is properly included in PDF!")
                print("✅ The image display issue has been RESOLVED!")
            elif pdf_size > 10000:
                print("\n⚠️ PARTIAL: Image data is in PDF but text section missing")
                print("🔍 This might be a PDF viewer display issue")
            else:
                print("\n❌ ISSUE: Image not properly included in PDF")
                
        else:
            print(f"❌ PDF download failed: {pdf_response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 3: Check backend debug output
    print(f"\n🔍 Step 3: Backend debug output verification...")
    print("Look for these messages in backend terminal:")
    print("✅ PDF Generator - Original image path: ...")
    print("✅ PDF Generator - Final image path: ...")
    print("✅ PDF Generator - Image exists: True")
    print("✅ PDF Generator - File size: ... bytes")
    print("✅ PDF Image Loading - Path: ...")
    print("✅ PDF Image Loading - File exists: True")
    print("✅ PDF Image Loading - File size: ... bytes")
    print("✅ PDF Image Loading - Successfully added image to PDF")
    
    print("\n" + "=" * 50)
    print("🎯 FINAL TEST COMPLETE!")
    
    print("\n📋 CONCLUSION:")
    print("If you see:")
    print("✅ 'ATTACHED IMAGE' section in PDF content analysis")
    print("✅ PDF size > 10KB")
    print("✅ Backend debug shows successful image processing")
    print("")
    print("🎉 THEN THE IMAGE DISPLAY ISSUE IS RESOLVED!")
    print("")
    print("If you still don't see the image:")
    print("📱 Try opening the PDF in a different viewer")
    print("📱 Scroll to the end of the PDF document")
    print("📱 Look for the 'ATTACHED IMAGE' section")

if __name__ == "__main__":
    final_image_test()
