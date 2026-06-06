#!/usr/bin/env python3
"""
Standalone test for JPG generation
"""

import sys
import os
from pathlib import Path

# Add backend paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'utils'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'training'))

def standalone_jpg_test():
    """Test JPG generation standalone"""
    
    print("🎯 STANDALONE JPG TEST")
    print("=" * 40)
    
    try:
        from jpg_generator import JPGReportGenerator
        
        # Create test complaint data
        complaint_data = {
            'complaint_id': 'TEST_123456',
            'citizen_name': 'Test User',
            'contact_number': '9876543210',
            'address': 'Test Address',
            'ward': 'Ward 12',
            'complaint_text': 'This is a test complaint for JPG generation with image',
            'urgency': 'High',
            'category': 'garbage',
            'department': 'Sanitation Department',
            'confidence': 0.85,
            'status': 'Pending',
            'timestamp': '2026-01-08T19:17:00',
            'image_path': 'test_image.jpg'
        }
        
        print("✅ Creating JPG generator...")
        jpg_generator = JPGReportGenerator()
        
        print("✅ Generating JPG report...")
        output_path = "STANDALONE_TEST_REPORT.jpg"
        jpg_generator.generate_complaint_report(complaint_data, output_path)
        
        # Check result
        if os.path.exists(output_path):
            file_size = os.path.getsize(output_path)
            print(f"✅ JPG created: {output_path}")
            print(f"✅ File size: {file_size:,} bytes ({file_size/1024:.1f} KB)")
            
            if file_size > 50000:
                print("🎉 SUCCESS: JPG contains image data!")
                print("✅ Open the JPG file to verify:")
                print("   • Complaint details")
                print("   • AI classification results")
                print("   • Embedded image")
                print("   • All in single JPEG file")
            else:
                print("⚠️ JPG might not contain image")
        else:
            print("❌ JPG creation failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 40)
    print("🎯 STANDALONE TEST COMPLETE!")

if __name__ == "__main__":
    standalone_jpg_test()
