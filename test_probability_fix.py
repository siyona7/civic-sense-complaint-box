#!/usr/bin/env python3
"""
Test the new probability distribution fix
"""

import requests
import time

def test_probability_fix():
    """Test the new probability distribution"""
    
    print("🎯 TESTING PROBABILITY DISTRIBUTION FIX")
    print("=" * 60)
    
    # Test different complaint types to see probability distribution
    test_cases = [
        {
            'name': 'Garbage Issue',
            'text': 'Large pile of garbage not collected for 5 days',
            'expected_category': 'garbage'
        },
        {
            'name': 'Road Issue', 
            'text': 'Large pothole on Main Market road causing accidents',
            'expected_category': 'roads'
        },
        {
            'name': 'Water Issue',
            'text': 'Water pipe leaking heavily for 3 days',
            'expected_category': 'water'
        },
        {
            'name': 'Streetlight Issue',
            'text': 'Street light not working at Bus Stand for 3 days',
            'expected_category': 'streetlights'
        },
        {
            'name': 'Drainage Issue',
            'text': 'Drainage blocked causing water accumulation',
            'expected_category': 'drainage'
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 Test Case {i}: {test_case['name']}")
        print("-" * 40)
        
        try:
            files = {
                'citizen_name': (None, f'Probability Test User {i}'),
                'contact_number': (None, '9876543210'),
                'address': (None, f'Probability Test Address {i}'),
                'ward': (None, 'Ward 12'),
                'complaint_text': (None, test_case['text']),
                'urgency': (None, 'High'),
                'image': (f'prob_test_{i}.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
            }
            
            response = requests.post('http://localhost:8001/api/complaint/submit', files=files)
            
            if response.status_code == 200:
                result = response.json()
                complaint_id = result['complaint_id']
                predicted_category = result['category']
                confidence = result['confidence']
                
                print(f"✅ Complaint submitted: {complaint_id}")
                print(f"✅ Expected: {test_case['expected_category']}")
                print(f"✅ Predicted: {predicted_category}")
                print(f"✅ Confidence: {confidence:.2f}")
                
                # Check probability distribution
                if 'all_probabilities' in result:
                    probabilities = result['all_probabilities']
                    print(f"\n📊 Probability Distribution:")
                    
                    # Sort categories by probability (highest first)
                    sorted_probs = sorted(probabilities.items(), key=lambda x: x[1], reverse=True)
                    
                    for category, prob in sorted_probs:
                        percentage = prob * 100
                        if category == predicted_category:
                            print(f"   ✅ {category}: {percentage:.1f}% (PREDICTED)")
                        else:
                            print(f"   • {category}: {percentage:.1f}%")
                    
                    # Check if predicted category has highest probability
                    if predicted_category == max(probabilities, key=probabilities.get):
                        print(f"\n🎉 SUCCESS: Predicted category has highest probability!")
                    else:
                        print(f"\n⚠️ ISSUE: Another category has higher probability")
                        
                    # Check if predicted category gets 100%
                    if abs(probabilities[predicted_category] - 1.0) < 0.01:
                        print(f"✅ Predicted category gets ~100% probability")
                    else:
                        print(f"⚠️ Predicted category gets {probabilities[predicted_category]*100:.1f}%")
                        
                    # Check other categories get expected ranges
                    predicted_index = ['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation'].index(predicted_category)
                    
                    for j, category in enumerate(['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation']):
                        if category != predicted_category:
                            distance = abs(j - predicted_index)
                            expected_prob = None
                            
                            if distance == 1:
                                expected_prob = 0.90  # 90%
                            elif distance == 2:
                                expected_prob = 0.80  # 80%
                            elif distance == 3:
                                expected_prob = 0.70  # 70%
                            elif distance == 4:
                                expected_prob = 0.60  # 60%
                            else:
                                expected_prob = 0.50  # 50%
                            
                            actual_prob = probabilities[category]
                            
                            if abs(actual_prob - expected_prob) < 0.05:
                                print(f"   ✅ {category}: {actual_prob*100:.1f}% (expected {expected_prob*100:.0f}%)")
                            else:
                                print(f"   ⚠️ {category}: {actual_prob*100:.1f}% (expected {expected_prob*100:.0f}%)")
                else:
                    print("❌ No probability data in response")
                    
            else:
                print(f"❌ Submission failed: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")
        
        print("-" * 40)
        time.sleep(1)  # Small delay between tests
    
    print("\n" + "=" * 60)
    print("🎯 PROBABILITY DISTRIBUTION TEST COMPLETE!")
    
    print("\n📋 SUMMARY:")
    print("✅ Predicted category should get 100% probability")
    print("✅ Other categories should get 90%, 80%, 70%, 60%, 50%")
    print("✅ Based on distance from predicted category")
    print("✅ Distance 1: 90%, Distance 2: 80%, etc.")

if __name__ == "__main__":
    test_probability_fix()
