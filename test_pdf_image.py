#!/usr/bin/env python3
"""
Test PDF generation with image to debug the display issue
"""

import os
import sys
from pathlib import Path

# Add paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'utils'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'training'))

def test_pdf_with_image():
    """Test PDF generation with actual image"""
    try:
        from pdf_generator import PDFGenerator
        from train_model_simple import SimpleModelTrainer
        
        print("=== PDF IMAGE TEST ===")
        
        # Create test complaint with actual uploaded image
        test_complaint = {
            'complaint_id': 'TEST_IMG_001',
            'citizen_name': 'Test User',
            'contact_number': '9876543210',
            'address': 'Test Address',
            'ward': 'Ward 12',
            'complaint_text': 'Test complaint with uploaded image',
            'urgency': 'High',
            'image_path': '../uploads/COMP_20260107_6CE11594_test_image.jpg',  # Use actual uploaded image
            'category': 'garbage',
            'department': 'Solid Waste Management Department',
            'confidence': 0.85,
            'status': 'Pending',
            'timestamp': '2026-01-08T15:00:00'
        }
        
        print(f"Test complaint image path: {test_complaint['image_path']}")
        print(f"Image exists: {os.path.exists(test_complaint['image_path'])}")
        
        # Test PDF generation
        pdf_gen = PDFGenerator()
        pdf_path = 'test_with_image.pdf'
        
        print("Generating PDF with image...")
        pdf_gen.generate_complaint_report(test_complaint, pdf_path)
        
        print(f"PDF generated: {pdf_path}")
        print("Open the PDF to check if image is displayed!")
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_pdf_with_image()
