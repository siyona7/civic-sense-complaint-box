#!/usr/bin/env python3
"""
Debug PDF Generator to identify issues
"""

import sys
import os
sys.path.append('backend')

try:
    from utils.pdf_generator_fixed import PDFGenerator
    print("✅ PDF Generator imported successfully")
    
    # Create test data
    test_data = {
        'complaint_id': 'TEST_001',
        'citizen_name': 'Test User',
        'contact_number': '9876543210',
        'address': 'Test Address',
        'ward': 'Ward 12',
        'complaint_text': 'Test complaint for debugging',
        'urgency': 'High',
        'category': 'garbage',
        'department': 'Solid Waste Management Department',
        'confidence': 0.95,
        'all_probabilities': {
            'garbage': 0.95,
            'roads': 0.02,
            'water': 0.01,
            'drainage': 0.01,
            'streetlights': 0.005,
            'sanitation': 0.005
        },
        'status': 'Pending',
        'timestamp': '2024-01-09T10:00:00',
        'image_paths': ['test_image_1.jpg', 'test_image_2.jpg']
    }
    
    # Create test images
    from PIL import Image as PILImage, ImageDraw
    for i in range(2):
        img = PILImage.new('RGB', (200, 200), color='red' if i == 0 else 'blue')
        draw = ImageDraw.Draw(img)
        draw.rectangle([50, 50, 150, 150], fill='white', outline='black', width=2)
        img.save(f'test_image_{i+1}.jpg', 'JPEG', quality=95)
    
    print("✅ Test images created")
    
    # Generate PDF
    generator = PDFGenerator()
    generator.generate_complaint_report(test_data, 'debug_test_report.pdf')
    
    print("✅ PDF generated: debug_test_report.pdf")
    
    # Check file size
    if os.path.exists('debug_test_report.pdf'):
        size = os.path.getsize('debug_test_report.pdf')
        print(f"📏 PDF size: {size} bytes ({size/1024:.1f} KB)")
        
        if size > 10000:  # More than 10KB
            print("✅ PDF size indicates images are embedded")
        else:
            print("❌ PDF size too small, images may not be embedded")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
