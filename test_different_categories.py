#!/usr/bin/env python3
"""
Test different complaint categories to verify prediction accuracy
"""

import requests
import json

def test_complaint_categories():
    """Test different complaint types"""
    
    test_cases = [
        {
            'name': 'Road Issue',
            'text': 'Large pothole on main road causing traffic accidents',
            'expected_category': 'roads'
        },
        {
            'name': 'Water Issue', 
            'text': 'Water pipe burst and flooding the street',
            'expected_category': 'water'
        },
        {
            'name': 'Garbage Issue',
            'text': 'Garbage not collected for weeks, bad smell',
            'expected_category': 'garbage'
        },
        {
            'name': 'Streetlight Issue',
            'text': 'Streetlight not working at night, safety concern',
            'expected_category': 'streetlights'
        }
    ]
    
    print("=== TESTING COMPLAINT CATEGORIES ===")
    
    for i, test_case in enumerate(test_cases):
        print(f"\n--- Test {i+1}: {test_case['name']} ---")
        print(f"Text: {test_case['text']}")
        print(f"Expected: {test_case['expected_category']}")
        
        try:
            data = {
                'citizen_name': 'Test User',
                'contact_number': '9876543210',
                'address': 'Test Address',
                'ward': 'Ward 12',
                'complaint_text': test_case['text'],
                'urgency': 'High'
            }
            
            response = requests.post('http://localhost:8000/api/complaint/submit', data=data)
            
            if response.status_code == 200:
                result = response.json()
                predicted = result['category']
                confidence = result['confidence']
                
                print(f"Predicted: {predicted} (confidence: {confidence:.2f})")
                
                if predicted == test_case['expected_category']:
                    print("✅ CORRECT")
                else:
                    print("❌ INCORRECT")
                
                print(f"Complaint ID: {result['complaint_id']}")
            else:
                print(f"❌ ERROR: {response.text}")
                
        except Exception as e:
            print(f"❌ EXCEPTION: {e}")
    
    print("\n=== TEST COMPLETED ===")

if __name__ == "__main__":
    test_complaint_categories()
