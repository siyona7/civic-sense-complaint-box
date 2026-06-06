#!/usr/bin/env python3
"""
Test complaint submission to debug the issue
"""

import requests
import json

def test_complaint_submission():
    """Test complaint submission with and without image"""
    
    # Test 1: Complaint without image
    print("=== TEST 1: Complaint WITHOUT Image ===")
    try:
        data = {
            'citizen_name': 'Test User',
            'contact_number': '9876543210',
            'address': 'Test Address',
            'ward': 'Ward 12',
            'complaint_text': 'Large pothole on main road causing accidents',
            'urgency': 'High'
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', data=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"SUCCESS: {result}")
        else:
            print(f"ERROR: {response.text}")
            
    except Exception as e:
        print(f"Exception: {e}")
    
    print("\n" + "="*50 + "\n")
    
    # Test 2: Complaint with dummy image path
    print("=== TEST 2: Complaint WITH Image Path ===")
    try:
        # Create a dummy image file for testing
        with open('test_image.txt', 'w') as f:
            f.write('dummy image data')
        
        files = {
            'citizen_name': (None, 'Test User'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Test complaint with image'),
            'urgency': (None, 'High'),
            'image': ('test_image.txt', open('test_image.txt', 'rb'), 'text/plain')
        }
        
        response = requests.post('http://localhost:8000/api/complaint/submit', files=files)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"SUCCESS: {result}")
        else:
            print(f"ERROR: {response.text}")
            
    except Exception as e:
        print(f"Exception: {e}")
    
    print("\n=== TEST COMPLETED ===")
    print("Check backend terminal for detailed debug output!")

if __name__ == "__main__":
    test_complaint_submission()
