#!/usr/bin/env python3
"""
Final test to verify probability distribution is working
"""

import requests
import json

def final_probability_test():
    """Final test for probability distribution"""
    
    print("🎯 FINAL PROBABILITY DISTRIBUTION TEST")
    print("=" * 50)
    
    # Test a single complaint
    try:
        files = {
            'citizen_name': (None, 'Final Probability Test'),
            'contact_number': (None, '9876543210'),
            'address': (None, 'Final Test Address'),
            'ward': (None, 'Ward 12'),
            'complaint_text': (None, 'Large pothole on Main Market road causing accidents'),
            'urgency': (None, 'High'),
            'image': ('final_prob_test.jpg', open('test_image.jpg', 'rb'), 'image/jpeg')
        }
        
        response = requests.post('http://localhost:8001/api/complaint/submit', files=files)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(json.dumps(result, indent=2))
            
            # Check if all probabilities are present
            if 'all_probabilities' in result:
                probabilities = result['all_probabilities']
                predicted_category = result['category']
                confidence = result['confidence']
                
                print(f"\n📊 Probability Analysis:")
                print(f"✅ Predicted Category: {predicted_category}")
                print(f"✅ Confidence: {confidence:.4f}")
                print(f"✅ Total Categories: {len(probabilities)}")
                
                # Check if predicted category has highest probability
                max_prob_category = max(probabilities, key=probabilities.get)
                max_prob_value = probabilities[max_prob_category]
                
                print(f"\n🎯 Probability Distribution:")
                for category, prob in probabilities.items():
                    percentage = prob * 100
                    if category == predicted_category:
                        print(f"   🏆 {category}: {percentage:.1f}% (PREDICTED)")
                    else:
                        print(f"   • {category}: {percentage:.1f}%")
                
                # Validation
                print(f"\n✅ VALIDATION:")
                if predicted_category == max_prob_category:
                    print(f"   ✅ Predicted category has highest probability: {max_prob_value*100:.1f}%")
                else:
                    print(f"   ❌ Predicted category does NOT have highest probability")
                    print(f"   ❌ Highest probability is: {max_prob_category} ({max_prob_value*100:.1f}%)")
                
                # Check if predicted gets close to 100%
                predicted_prob = probabilities[predicted_category]
                if predicted_prob > 0.95:
                    print(f"   ✅ Predicted category gets {predicted_prob*100:.1f}% (close to 100%)")
                elif predicted_prob > 0.80:
                    print(f"   ⚠️ Predicted category gets {predicted_prob*100:.1f}% (good but not 100%)")
                else:
                    print(f"   ❌ Predicted category gets only {predicted_prob*100:.1f}% (too low)")
                
                # Check distribution pattern
                predicted_index = ['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation'].index(predicted_category)
                
                print(f"\n📋 Other Categories Analysis:")
                for i, category in enumerate(['garbage', 'roads', 'water', 'drainage', 'streetlights', 'sanitation']):
                    if category != predicted_category:
                        distance = abs(i - predicted_index)
                        actual_prob = probabilities[category]
                        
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
                        
                        if abs(actual_prob - expected_prob) < 0.05:
                            print(f"   ✅ {category}: {actual_prob*100:.1f}% (expected {expected_prob*100:.0f}%) ✓")
                        else:
                            print(f"   ⚠️ {category}: {actual_prob*100:.1f}% (expected {expected_prob*100:.0f}%) ✗")
                
            else:
                print("❌ No probabilities in response")
                
        else:
            print(f"❌ Submission failed: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Exception: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 50)
    print("🎯 FINAL PROBABILITY TEST COMPLETE!")

if __name__ == "__main__":
    final_probability_test()
