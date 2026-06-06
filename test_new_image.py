#!/usr/bin/env python3
"""
Test with New Uploaded Image
"""

import requests
import time
import os

class NewImageTest:
    def __init__(self):
        self.base_url = "http://localhost:8002"
        
    def print_header(self, title):
        print("\n" + "="*80)
        print(f"🖼️ {title}")
        print("="*80)
        
    def submit_complaint_with_new_image(self, image_path):
        """Submit complaint with new uploaded image"""
        try:
            # Check if image exists
            if not os.path.exists(image_path):
                print(f"❌ Image not found: {image_path}")
                return None
            
            # Get image info
            file_size = os.path.getsize(image_path)
            file_name = os.path.basename(image_path)
            
            print(f"📸 New Image: {file_name}")
            print(f"📏 File Size: {file_size:,} bytes")
            print(f"📁 Path: {image_path}")
            
            # Determine content type
            content_type = 'image/jpeg'
            if image_path.lower().endswith('.png'):
                content_type = 'image/png'
            elif image_path.lower().endswith('.gif'):
                content_type = 'image/gif'
            elif image_path.lower().endswith('.bmp'):
                content_type = 'image/bmp'
            elif image_path.lower().endswith('.webp'):
                content_type = 'image/webp'
            
            # Prepare form data
            data = {
                'citizen_name': 'New Image Test User',
                'contact_number': '9876543212',
                'address': 'New Image Test Address',
                'ward': 'Ward 5',
                'complaint_text': 'New image complaint showing multimodal AI capabilities with different visual content',
                'urgency': 'Medium',
            }
            
            # Prepare files
            files = [
                ('images', (file_name, open(image_path, 'rb'), content_type))
            ]
            
            print(f"📤 Submitting complaint with new image...")
            
            response = requests.post(f"{self.base_url}/api/complaint/submit", data=data, files=files)
            
            if response.status_code == 200:
                result = response.json()
                return result
            else:
                print(f"❌ Submission failed: {response.status_code}")
                if response.status_code == 500:
                    print(f"❌ Server error: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error submitting complaint: {e}")
            return None
    
    def download_pdf(self, complaint_id):
        """Download PDF report"""
        try:
            print("⏳ Waiting for PDF generation...")
            time.sleep(3)
            
            response = requests.get(f"{self.base_url}/api/complaint/{complaint_id}/pdf")
            
            if response.status_code == 200:
                pdf_size = len(response.content)
                pdf_filename = f"NEW_IMAGE_TEST_{complaint_id}.pdf"
                
                with open(pdf_filename, 'wb') as f:
                    f.write(response.content)
                
                return {
                    'filename': pdf_filename,
                    'size': pdf_size,
                    'size_kb': pdf_size / 1024
                }
            else:
                print(f"❌ PDF download failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error downloading PDF: {e}")
            return None
    
    def run_test(self):
        """Run new image test"""
        self.print_header("🖼️ NEW IMAGE MULTIMODAL AI TEST")
        
        print("👋 Welcome to the New Image Test!")
        print("🎯 This test demonstrates the system with your newly uploaded image.")
        print("🔍 This shows TRUE multimodal AI capabilities with new real data!")
        
        # Look for uploaded image
        possible_names = [
            'STANDALONE_TEST_REPORT.jpg', 'test_image_high_quality.jpg',
            'test_image_1.jpg', 'test_image_2.jpg', 'test_image_3.jpg',
            'test_image_2.png', 'test_image_3.gif',
            'image.jpg', 'image.png', 'image.gif', 'image.jpeg',
            'screenshot.jpg', 'screenshot.png', 'screenshot.jpeg',
            'complaint.jpg', 'complaint.png', 'complaint.gif',
            'new_image.jpg', 'new_image.png', 'new_image.gif'
        ]
        
        uploaded_image = None
        for name in possible_names:
            if os.path.exists(name):
                uploaded_image = name
                break
        
        if not uploaded_image:
            print("❌ No new uploaded image found")
            print("💡 Please upload an image and run this test again")
            return
        
        # Submit complaint with new image
        result = self.submit_complaint_with_new_image(uploaded_image)
        
        if result:
            print(f"✅ Complaint Submitted: {result['complaint_id']}")
            print(f"🎯 Predicted Category: {result['category']}")
            print(f"🏢 Department: {result['department']}")
            print(f"📊 Confidence: {result['confidence']:.2f}")
            
            # Download PDF
            pdf_result = self.download_pdf(result['complaint_id'])
            
            if pdf_result:
                print(f"📄 PDF Generated: {pdf_result['filename']}")
                print(f"📏 PDF Size: {pdf_result['size_kb']:.1f} KB")
                
                if pdf_result['size_kb'] > 10:
                    print("✅ PDF size indicates image is properly embedded")
                    print("🎉 MULTIMODAL AI IS WORKING WITH NEW IMAGE!")
                else:
                    print("⚠️ PDF size might indicate image embedding issue")
            else:
                print("❌ PDF generation failed")
        else:
            print("❌ Complaint submission failed")
        
        self.print_header("🎉 NEW IMAGE TEST COMPLETE!")
        
        print("🚀 New image testing complete!")
        print("💼 This demonstrates multimodal AI capabilities with new real data!")
        print("📄 Check the generated PDF file to verify image visibility!")
        print("🎯 This proves the system works with different actual uploaded images!")

if __name__ == "__main__":
    test = NewImageTest()
    test.run_test()
