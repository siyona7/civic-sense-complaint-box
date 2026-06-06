#!/usr/bin/env python3
"""
Test complaint submission with real image
"""

import requests
import json

def test_complaint_with_image():
    """Test complaint submission with real image"""
    
    print("=== TEST: Complaint WITH Real Image ===")
    try:
        files = {
            'citizen_name': (None, 'Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Test complaint with real image'),
            'urgency': (None, 'High'),
            'image': ('test_image.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"SUCCESS: {result}")
            print(f"Complaint ID: {result['complaint_id']}")
            
            # Test PDF download
            complaint_id = result['complaint_id']
            pdf_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/pdf")
            print(f"PDF Download Status: {pdf_response.status_code}")
            
            if pdf_response.status_code == 200:
                with open(f"{complaint_id}_report.pdf", 'wb') as f:
                    f.write(pdf_response.content)
                print(f"PDF downloaded: {complaint_id}_report.pdf")
            else:
                print(f"PDF Error: {pdf_response.text}")
        else:
            print(f"ERROR: {response.text}")
            
    except Exception as e:
        print(f"Exception: {e}")
    
    print("\n=== TEST COMPLETED ===")
    print("Check backend terminal for detailed debug output!")

if __name__ == "__main__":
    test_complaint_with_image()
