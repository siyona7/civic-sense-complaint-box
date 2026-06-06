#!/usr/bin/env python3
"""
Simple test to verify JPG generation
"""

import requests

def simple_jpg_test():
    """Simple test for JPG generation"""
    
    print("🎯 SIMPLE JPG TEST")
    print("=" * 30)
    
    # Submit complaint
    try:
        files = {
            'citizen_name': (None, 'Simple Test'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Simple Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Simple test for JPG generation'),
            'urgency': (None, 'High'),
            'image': ('simple_test.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            complaint_id = result['complaint_id']
            print(f"✅ Complaint submitted: {complaint_id}")
            
            # Try to download JPG
            jpg_response = requests.get(f"http://localhost:8000/api/complaint/{complaint_id}/jpg")
            
            if jpg_response.status_code == 200:
                jpg_size = len(jpg_response.content)
                print(f"✅ JPG downloaded: {jpg_size:,} bytes")
                
                if jpg_size > 10000:
                    print("🎉 SUCCESS: JPG report contains image!")
                    print("✅ Open the downloaded JPG to verify")
                else:
                    print("❌ JPG might not contain image")
            else:
                print(f"❌ JPG download failed: {jpg_response.status_code}")
        else:
            print(f"❌ Submission failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")

if __name__ == "__main__":
    simple_jpg_test()
