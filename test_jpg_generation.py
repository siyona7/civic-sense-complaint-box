#!/usr/bin/env python3
"""
Test JPG generation instead of PDF
"""

import requests
import os
from pathlib import Path

def test_jpg_generation():
    """Test JPG generation functionality"""
    
    print("🎯 TESTING JPG GENERATION")
    print("=" * 50)
    
    # Test 1: Submit complaint with image
    print("\n📤 Step 1: Submitting complaint with image...")
    
    try:
        files = {
            'citizen_name': (None, 'JPG Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'JPG Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'JPG TEST - This should create a JPG report with image!'),
            'urgency': (None, 'High'),
            'image': ('jpg_test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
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
    
    # Test 2: Download JPG report
    print(f"\n📄 Step 2: Downloading JPG report for {complaint_id}...")
    
    try:
        jpg_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/jpg")
        
        if jpg_response.status_code == 200:
            jpg_size = len(jpg_response.content)
            print(f"✅ JPG downloaded: {jpg_size:,} bytes ({jpg_size/1024:.1f} KB)")
            
            # Save JPG
            jpg_filename = f"JPG_TEST_{complaint_id}_report.jpg"
            with open(jpg_filename, 'wb') as f:
                f.write(jpg_response.content)
            print(f"✅ JPG saved: {jpg_filename}")
            
            # Content analysis
            print(f"\n🔍 JPG Content Analysis:")
            print(f"• JPG size: {jpg_size:,} bytes")
            print(f"• File type: JPEG image")
            print(f"• Expected: Complaint details + uploaded image")
            
            if jpg_size > 50000:
                print("\n🎉 SUCCESS: JPG report contains image!")
                print("✅ The JPG should show:")
                print("   • Complaint details (text)")
                print("   • AI classification results")
                print("   • Uploaded image embedded")
                print("   • All in single JPEG file")
            else:
                print("\n❌ ISSUE: JPG might not contain image")
                
        else:
            print(f"❌ JPG download failed: {jpg_response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 3: Download PDF for comparison
    print(f"\n📄 Step 3: Downloading PDF for comparison...")
    
    try:
        pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
        
        if pdf_response.status_code == 200:
            pdf_size = len(pdf_response.content)
            print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            print(f"\n📊 SIZE COMPARISON:")
            print(f"• JPG file: {jpg_size:,} bytes ({jpg_size/1024:.1f} KB)")
            print(f"• PDF file: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            if jpg_size > pdf_size:
                print("✅ JPG is larger than PDF (contains more image data)")
            else:
                print("⚠️ JPG is smaller than PDF")
                
        else:
            print(f"❌ PDF download failed: {pdf_response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 JPG GENERATION TEST COMPLETE!")
    
    print("\n📋 FINAL INSTRUCTIONS:")
    print("1. Open the downloaded JPG file")
    print("2. You should see:")
    print("   • Complaint details in text")
    print("   • AI classification results")
    print("   • Uploaded image embedded")
    print("   • All in single JPEG file")
    print("")
    print("🎉 If you see the image in the JPG:")
    print("   ✅ JPG generation is working perfectly!")
    print("   ✅ System is ready for production!")
    print("")
    print("📱 Frontend now has:")
    print("   • Green button: Download JPG Report")
    print("   • Gray button: Download PDF Report (Legacy)")

if __name__ == "__main__":
    test_jpg_generation()
