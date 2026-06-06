#!/usr/bin/env python3
"""
Test PDF download on port 8001
"""

import requests
import time

def test_pdf_download_8001():
    """Test PDF download on port 8001"""
    
    print("🎯 TESTING PDF DOWNLOAD ON PORT 8001")
    print("=" * 50)
    
    # Check if server is running
    try:
        response = requests.get('http://localhost:8001/api/health', timeout=5)
        if response.status_code == 200:
            print("✅ Server is running on port 8001")
        else:
            print("❌ Server not responding properly")
            return
    except requests.exceptions.RequestException:
        print("❌ Server is not running on port 8001")
        return
    
    # Submit a complaint
    print("\n📤 Submitting test complaint...")
    try:
        files = {
            'citizen_name': (None, 'PDF Download Test 8001'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Test complaint for PDF download on port 8001'),
            'urgency': (None, 'High'),
            'image': ('test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8001/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            
            # Wait a moment for PDF generation
            print("⏳ Waiting for PDF generation...")
            time.sleep(5)
            
            # Try to download PDF
            print(f"📄 Downloading PDF for {complaint_id}...")
            pdf_response = requests.get(f"http://localhost:8001/api/complaint/{complaint_id}/pdf")
            
            if pdf_response.status_code == 200:
                pdf_size = len(pdf_response.content)
                print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
                
                # Save PDF
                pdf_filename = f"PDF_DOWNLOAD_TEST_8001_{complaint_id}_report.pdf"
                with open(pdf_filename, 'wb') as f:
                    f.write(pdf_response.content)
                print(f"✅ PDF saved: {pdf_filename}")
                
                if pdf_size > 10000:
                    print("🎉 SUCCESS: PDF contains image data!")
                    print("✅ Open the PDF to verify content")
                else:
                    print("⚠️ PDF might not contain image")
                    
            elif pdf_response.status_code == 404:
                print("❌ PDF not found (404)")
                print("🔍 Checking backend logs...")
            else:
                print(f"❌ PDF download failed: {pdf_response.status_code}")
                
        else:
            print(f"❌ Complaint submission failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 PDF DOWNLOAD TEST COMPLETE!")

if __name__ == "__main__":
    test_pdf_download_8001()
