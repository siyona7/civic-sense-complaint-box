#!/usr/bin/env python3
"""
Manual test to check PDF generation with image
"""

import sys
import os
from pathlib import Path

# Add paths
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'utils'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'training'))

def manual_pdf_test():
    """Manually test PDF generation"""
    
    try:
        from pdf_generator import PDFGenerator
        
        print("🧪 MANUAL PDF GENERATION TEST")
        print("=" * 40)
        
        # Create test complaint with actual image
        test_complaint = {
            'complaint_id': 'MANUAL_TEST_001',
            'citizen_name': 'Manual Test User',
            'contact_number': '9876543210',
            'address': 'Manual Test Address',
            'ward': 'Ward 12',
            'complaint_text': 'Manual test complaint with image',
            'urgency': 'High',
            'image_path': '../uploads/COMP_20260108_79AB4CEE_debug_image.jpg',  # Use actual uploaded image
            'category': 'roads',
            'department': 'Public Works Department',
            'confidence': 0.75,
            'status': 'Pending',
            'timestamp': '2026-01-08T18:30:00'
        }
        
        print(f"📝 Test complaint created")
        print(f"🖼️ Image path: {test_complaint['image_path']}")
        print(f"📁 Image exists: {os.path.exists(test_complaint['image_path'])}")
        
        # Generate PDF
        pdf_gen = PDFGenerator()
        pdf_path = 'manual_test_report.pdf'
        
        print(f"📄 Generating PDF: {pdf_path}")
        pdf_gen.generate_complaint_report(test_complaint, pdf_path)
        
        # Check PDF size
        if os.path.exists(pdf_path):
            pdf_size = os.path.getsize(pdf_path)
            print(f"✅ PDF generated: {pdf_size:,} bytes ({pdf_size/1024:.1f} KB)")
            
            if pdf_size > 10000:
                print("✅ PDF size indicates image included")
            else:
                print("❌ PDF size suggests no image")
                
            print(f"📂 PDF saved as: {pdf_path}")
            print("🔍 Please open this PDF manually to check if image is visible")
            
        else:
            print("❌ PDF generation failed")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    manual_pdf_test()
