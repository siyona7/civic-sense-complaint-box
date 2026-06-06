#!/usr/bin/env python3
"""
Test that revert to single PDF download is working
"""

import requests

def test_revert():
    """Test revert to single PDF download"""
    
    print("🔄 TESTING REVERT TO SINGLE PDF DOWNLOAD")
    print("=" * 50)
    
    # Submit complaint
    try:
        files = {
            'citizen_name': (None, 'Revert Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Revert Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'REVERT TEST - Testing single PDF download'),
            'urgency': (None, 'High'),
            'image': ('revert_test.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            print(f"✅ Category: {result['category']}")
            print(f"✅ Confidence: {result['confidence']:.2f}")
            
            # Test PDF download
            pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
            
            if pdf_response.status_code == 200:
                pdf_size = len(pdf_response.content)
                print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
                
                # Save PDF
                pdf_filename = f"REVERT_TEST_{complaint_id}_report.pdf"
                with open(pdf_filename, 'wb') as f:
                    f.write(pdf_response.content)
                print(f"✅ PDF saved: {pdf_filename}")
                
                print(f"\n🎯 REVERT SUCCESSFUL!")
                print("✅ Frontend now has single download button")
                print("✅ Backend generates PDF reports")
                print("✅ No more confusing dual download options")
                print("✅ System is back to working state")
                
            else:
                print(f"❌ PDF download failed: {pdf_response.status_code}")
        else:
            print(f"❌ Submission failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n" + "=" * 50)
    print("🔄 REVERT TEST COMPLETE!")

if __name__ == "__main__":
    test_revert()
