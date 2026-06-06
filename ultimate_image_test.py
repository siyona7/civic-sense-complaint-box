#!/usr/bin/env python3
"""
Ultimate test to verify image display with enhanced visibility
"""

import requests
import os
from pathlib import Path

def ultimate_image_test():
    """Ultimate test with enhanced image display"""
    
    print("🎯 ULTIMATE IMAGE DISPLAY TEST")
    print("=" * 50)
    
    # Submit complaint with image
    try:
        files = {
            'citizen_name': (None, 'Ultimate Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Ultimate Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'ULTIMATE TEST - This image should be clearly visible!'),
            'urgency': (None, 'High'),
            'image': ('ultimate_test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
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
    
    # Download PDF
    try:
        pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
        
        if pdf_response.status_code == 200:
            pdf_size = len(pdf_response.content)
            print(f"\n📄 PDF Analysis:")
            print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            # Save PDF
            pdf_filename = f"ULTIMATE_TEST_{complaint_id}_report.pdf"
            with open(pdf_filename, 'wb') as f:
                f.write(pdf_response.content)
            print(f"✅ PDF saved: {pdf_filename}")
            
            # Content analysis
            content_str = pdf_response.content.decode('latin-1', errors='ignore')
            
            print(f"\n🔍 Enhanced PDF Content:")
            print(f"• PDF size: {pdf_size:,} bytes")
            print(f"• Contains 'ATTACHED IMAGE': {'Yes' if 'ATTACHED IMAGE' in content_str else 'No'}")
            print(f"• Contains 'Image File:': {'Yes' if 'Image File:' in content_str else 'No'}")
            print(f"• Contains 'successfully embedded': {'Yes' if 'successfully embedded' in content_str else 'No'}")
            print(f"• Contains image stream: {'Yes' if 'stream' in content_str.lower() else 'No'}")
            
            if pdf_size > 10000 and 'ATTACHED IMAGE' in content_str:
                print("\n🎉 SUCCESS: Image section is properly included!")
                print("✅ The image should now be clearly visible!")
                print(f"✅ Open: {pdf_filename}")
                print("✅ Look for 'ATTACHED IMAGE' section with:")
                print("   - Image file information")
                print("   - Large centered image (5x4 inches)")
                print("   - Confirmation message")
            else:
                print("\n⚠️ ISSUE: Image section not properly detected")
                
        else:
            print(f"❌ PDF download failed: {pdf_response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 ULTIMATE TEST COMPLETE!")
    
    print("\n📋 FINAL INSTRUCTIONS:")
    print("1. Open the generated PDF file")
    print("2. Scroll to the 'ATTACHED IMAGE' section")
    print("3. You should see:")
    print("   - Image file name and size")
    print("   - Large centered image (5x4 inches)")
    print("   - 'Image successfully embedded' message")
    print("")
    print("🎉 If you see these elements, the image display is WORKING!")

if __name__ == "__main__":
    ultimate_image_test()
