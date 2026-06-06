#!/usr/bin/env python3
"""
Test script to identify and fix image upload issues
"""

import os
import sys
from pathlib import Path

def test_paths():
    """Test all path configurations"""
    print("=== PATH TESTING ===")
    
    # Current working directory
    current_dir = os.getcwd()
    print(f"Current working directory: {current_dir}")
    
    # Test uploads directory
    uploads_relative = "../uploads"
    uploads_absolute = os.path.abspath(uploads_relative)
    print(f"Uploads relative: {uploads_relative}")
    print(f"Uploads absolute: {uploads_absolute}")
    print(f"Uploads exists: {os.path.exists(uploads_absolute)}")
    
    # Create uploads if needed
    Path(uploads_absolute).mkdir(exist_ok=True)
    
    # Test reports directory
    reports_relative = "../reports"
    reports_absolute = os.path.abspath(reports_relative)
    print(f"Reports relative: {reports_relative}")
    print(f"Reports absolute: {reports_absolute}")
    print(f"Reports exists: {os.path.exists(reports_absolute)}")
    
    # Create reports if needed
    Path(reports_absolute).mkdir(exist_ok=True)
    
    print("\n=== DIRECTORIES CREATED/VERIFIED ===")
    return True

def test_image_processing():
    """Test image processing with sample"""
    print("\n=== IMAGE PROCESSING TEST ===")
    
    try:
        # Import PDF generator with correct path
        sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'utils'))
        from pdf_generator import PDFGenerator
        
        # Create test complaint data
        test_complaint = {
            'complaint_id': 'TEST_001',
            'citizen_name': 'Test User',
            'contact_number': '9876543210',
            'address': 'Test Address',
            'ward': 'Ward 12',
            'complaint_text': 'Test complaint with image',
            'urgency': 'High',
            'image_path': '../uploads/test_image.jpg',  # Test path
            'category': 'roads',
            'department': 'Public Works Department',
            'confidence': 0.85,
            'status': 'Pending',
            'timestamp': '2026-01-07T01:00:00'
        }
        
        # Test PDF generation
        pdf_gen = PDFGenerator()
        pdf_path = '../reports/test_report.pdf'
        
        print("Generating PDF with test image path...")
        pdf_gen.generate_complaint_report(test_complaint, pdf_path)
        
        print(f"PDF generated successfully: {pdf_path}")
        print("Check if image appears in PDF!")
        
        return True
        
    except Exception as e:
        print(f"Error in image processing test: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Testing image upload and PDF generation fixes...")
    
    # Test paths
    if test_paths():
        # Test image processing
        test_image_processing()
    
    print("\n=== TEST COMPLETED ===")
    print("If this works, the main application should work too!")
