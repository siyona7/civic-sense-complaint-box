#!/usr/bin/env python3
"""
Test keyword detection directly
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'training'))

from train_model_simple import SimpleModelTrainer

def test_keyword_detection():
    """Test keyword detection directly"""
    
    print("🎯 TESTING KEYWORD DETECTION")
    print("=" * 40)
    
    # Initialize trainer
    trainer = SimpleModelTrainer()
    
    # Load model
    try:
        trainer.load_model()
        print("✅ Model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return
    
    # Test cases
    test_cases = [
        {
            'text': 'Drainage blocked causing water accumulation',
            'expected': 'drainage'
        },
        {
            'text': 'Water not draining properly due to blocked drainage system',
            'expected': 'drainage'
        },
        {
            'text': 'Drainage system overflowing during rain',
            'expected': 'drainage'
        },
        {
            'text': 'Clear water supply pipe broken',
            'expected': 'water'
        },
        {
            'text': 'Large pothole on Main Market road',
            'expected': 'roads'
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 Test {i}:")
        print(f"Text: {test_case['text']}")
        print(f"Expected: {test_case['expected']}")
        
        try:
            result = trainer.predict(test_case['text'])
            predicted = result['category']
            confidence = result['confidence']
            
            print(f"Predicted: {predicted}")
            print(f"Confidence: {confidence:.2f}")
            
            if predicted == test_case['expected']:
                print("🎉 CORRECT!")
            else:
                print("❌ INCORRECT!")
                
            # Show probabilities
            if 'all_probabilities' in result:
                print("Probabilities:")
                for cat, prob in result['all_probabilities'].items():
                    print(f"  {cat}: {prob*100:.1f}%")
            
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 40)
    
    print("\n🎯 KEYWORD DETECTION TEST COMPLETE!")

if __name__ == "__main__":
    test_keyword_detection()
