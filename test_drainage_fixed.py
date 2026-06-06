#!/usr/bin/env python3
"""
Test fixed drainage classification
"""

import requests
import time

def test_drainage_fixed():
    """Test fixed drainage classification"""
    
    print("🎯 TESTING FIXED DRAINAGE CLASSIFICATION")
    print("=" * 50)
    
    # Test drainage-specific complaints
    drainage_tests = [
        {
            'name': 'Drainage Blockage',
            'text': 'Drainage blocked causing water accumulation on Main Street',
            'expected': 'drainage'
        },
        {
            'name': 'Drainage System Issue',
            'text': 'Water not draining properly due to blocked drainage system',
            'expected': 'drainage'
        },
        {
            'name': 'Drainage Overflow',
            'text': 'Drainage system overflowing during rain',
            'expected': 'drainage'
        },
        {
            'name': 'Water Supply Issue',
            'text': 'Clear water supply pipe broken',
            'expected': 'water'
        }
    ]
    
    for i, test_case in enumerate(drainage_tests, 1):
        print(f"\n📋 Test {i}: {test_case['name']}")
        print("-" * 40)
        
        try:
            files = {
                'citizen_name': (None, f'Drainage Fixed Test {i}'),
                'contact_number': (None, '9876543210'),
                'address': (None, f'Drainage Fixed Test Address {i}'),
                'ward': (None, 'Ward 12'),
                'complaint_text': (None, test_case['text']),
                'urgency': (None, 'High'),
                'image': (f'drainage_fixed_{i}.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
            }
            
            response = requests.post('http://localhost:8002/api/complaint/submit', files=files)
            
            if response.status_code == 200:
                result = response.json()
                complaint_id = result['complaint_id']
                predicted_category = result['category']
                expected_category = test_case['expected']
                department = result['department']
                confidence = result['confidence']
                
                print(f"✅ Complaint submitted: {complaint_id}")
                print(f"✅ Text: {test_case['text']}")
                print(f"✅ Expected: {expected_category}")
                print(f"✅ Predicted: {predicted_category}")
                print(f"✅ Department: {department}")
                print(f"✅ Confidence: {confidence:.2f}")
                
                # Check if classification is correct
                if predicted_category == expected_category:
                    print(f"🎉 CORRECT: {predicted_category} matches expected {expected_category}")
                else:
                    print(f"❌ INCORRECT: {predicted_category} does not match expected {expected_category}")
                
                # Wait for PDF generation
                print("⏳ Waiting for PDF generation...")
                time.sleep(3)
                
                # Download PDF
                print(f"📄 Downloading PDF for {complaint_id}...")
                pdf_response = requests.get(f"http://localhost:8002/api/complaint/{complaint_id}/pdf")
                
                if pdf_response.status_code == 200:
                    pdf_size = len(pdf_response.content)
                    print(f"✅ PDF downloaded: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
                    
                    # Save PDF
                    pdf_filename = f"DRAINAGE_FIXED_{i}_{complaint_id}_report.pdf"
                    with open(pdf_filename, 'wb') as f:
                        f.write(pdf_response.content)
                    print(f"✅ PDF saved: {pdf_filename}")
                    
                    if pdf_size > 10000:
                        print(f"✅ PDF contains image data")
                    else:
                        print(f"⚠️ PDF might not contain image")
                else:
                    print(f"❌ PDF download failed: {pdf_response.status_code}")
                    
            else:
                print(f"❌ Submission failed: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")
        
        print("-" * 40)
        time.sleep(1)  # Small delay between tests
    
    print("\n" + "=" * 50)
    print("🎯 DRAINAGE FIXED TEST COMPLETE!")
    
    print("\n📋 EXPECTED RESULTS:")
    print("✅ Drainage complaints should be classified as 'drainage'")
    print("✅ Water complaints should be classified as 'water'")
    print("✅ Should see keyword detection messages in backend logs")
    print("✅ PDF should contain single clear image")

if __name__ == "__main__":
    test_drainage_fixed()
