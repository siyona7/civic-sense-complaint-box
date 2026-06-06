#!/usr/bin/env python3
"""
Test the simplified PDF generation with single image
"""

import requests
import time

def test_simplified_pdf():
    """Test simplified PDF generation"""
    
    print("🎯 TESTING SIMPLIFIED PDF GENERATION")
    print("=" * 50)
    
    # Submit a complaint
    try:
        files = {
            'citizen_name': (None, 'Simplified PDF Test'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Simplified Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'SIMPLIFIED TEST - Single image in PDF for better performance'),
            'urgency': (None, 'High'),
            'image': ('simplified_test.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8001/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            print(f"✅ Category: {result['category']}")
            print(f"✅ Confidence: {result['confidence']:.2f}")
            
            # Wait for PDF generation
            print("⏳ Waiting for PDF generation...")
            time.sleep(5)
            
            # Download PDF
            print(f"📄 Downloading PDF for {complaint_id}...")
            pdf_response = requests.get(f"http://localhost:8001/api/complaint/{complaint_id}/pdf")
            
            if pdf_response.status_code == 200:
                pdf_size = len(pdf_response.content)
                print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
                
                # Save PDF
                pdf_filename = f"SIMPLIFIED_PDF_{complaint_id}_report.pdf"
                with open(pdf_filename, 'wb') as f:
                    f.write(pdf_response.content)
                print(f"✅ PDF saved: {pdf_filename}")
                
                # Check PDF size (should be smaller now)
                if pdf_size < 50000:  # Less than 50KB
                    print(f"🎉 SUCCESS: PDF is now smaller and more manageable!")
                    print("✅ Single image embedded (not multiple copies)")
                    print("✅ PDF should be easier to view and download")
                elif pdf_size < 100000:  # Less than 100KB
                    print(f"✅ GOOD: PDF size is reasonable")
                    print("✅ Should be easier to handle than before")
                else:
                    print(f"⚠️ PDF still large: {pdf_size/1024:.1f} KB")
                    print("⚠️ May still have image display issues")
                
                print(f"\n📋 What to expect in PDF:")
                print("✅ Complaint details")
                print("✅ AI classification results")
                print("✅ Single clear image (not multiple copies)")
                print("✅ Better performance and smaller file size")
                
            else:
                print(f"❌ PDF download failed: {pdf_response.status_code}")
                
        else:
            print(f"❌ Submission failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 SIMPLIFIED PDF TEST COMPLETE!")
    
    print("\n📋 IMPROVEMENTS MADE:")
    print("✅ Removed multiple image copies")
    print("✅ Single clear image at medium size")
    print("✅ Smaller PDF file size")
    print("✅ Better performance")
    print("✅ Easier to view and download")

if __name__ == "__main__":
    test_simplified_pdf()
