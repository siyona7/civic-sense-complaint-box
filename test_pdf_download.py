#!/usr/bin/env python3
"""
Test PDF download functionality
"""

import requests
import time

def test_pdf_download():
    """Test PDF download functionality"""
    
    print("🎯 TESTING PDF DOWNLOAD")
    print("=" * 40)
    
    # Check if server is running
    try:
        response = requests.get('http://localhost:8000/api/health', timeout=5)
        if response.status_code == 200:
            print("✅ Server is running")
        else:
            print("❌ Server not responding properly")
            return
    except requests.exceptions.RequestException:
        print("❌ Server is not running")
        print("📋 Please start the server:")
        print("   cd backend")
        print("   python -m api.main")
        return
    
    # Submit a complaint
    print("\n📤 Submitting test complaint...")
    try:
        files = {
            'citizen_name': (None, 'PDF Download Test'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Test complaint for PDF download'),
            'urgency': (None, 'High'),
            'image': ('test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            
            # Wait a moment for PDF generation
            print("⏳ Waiting for PDF generation...")
            time.sleep(3)
            
            # Try to download PDF
            print(f"📄 Downloading PDF for {complaint_id}...")
            pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
            
            if pdf_response.status_code == 200:
                pdf_size = len(pdf_response.content)
                print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
                
                # Save PDF
                pdf_filename = f"PDF_DOWNLOAD_TEST_{complaint_id}_report.pdf"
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
                print("🔍 Possible causes:")
                print("   • PDF generation failed")
                print("   • Background task not completed")
                print("   • File path issue")
            else:
                print(f"❌ PDF download failed: {pdf_response.status_code}")
                
        else:
            print(f"❌ Complaint submission failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 40)
    print("🎯 PDF DOWNLOAD TEST COMPLETE!")

if __name__ == "__main__":
    test_pdf_download()
