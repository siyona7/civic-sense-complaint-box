#!/usr/bin/env python3
"""
🔍 IMAGE VISIBILITY TEST - Comprehensive PDF Image Testing

This script specifically tests image visibility in PDF reports
to ensure the multimodal project works correctly.

Author: [Your Name]
"""

import requests
import time
import os
from pathlib import Path

class ImageVisibilityTest:
    def __init__(self):
        self.base_url = "http://localhost:8002"
        self.test_results = []
        
    def print_header(self, title):
        """Print formatted header"""
        print("\n" + "="*80)
        print(f"🔍 {title}")
        print("="*80)
        
    def print_subheader(self, title):
        """Print formatted subsection header"""
        print(f"\n📋 {title}")
        print("-"*60)
    
    def create_test_image(self):
        """Create a high-quality test image"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a colorful test image
            img = Image.new('RGB', (800, 600), color='lightblue')
            draw = ImageDraw.Draw(img)
            
            # Add colorful shapes
            draw.rectangle([50, 50, 750, 550], fill='white', outline='black', width=3)
            draw.ellipse([100, 100, 300, 200], fill='red')
            draw.polygon([(400, 150), (500, 250), (350, 250)], fill='green')
            
            # Add text
            try:
                font = ImageFont.truetype("arial.ttf", 40)
            except:
                font = ImageFont.load_default()
            
            text_lines = [
                "MULTIMODAL AI TEST",
                "Image Visibility Check",
                f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}"
            ]
            
            y_offset = 350
            for line in text_lines:
                bbox = draw.textbbox((0, 0), line, font=font)
                text_width = bbox[2] - bbox[0]
                x = (800 - text_width) // 2
                draw.text((x, y_offset), line, fill='black', font=font)
                y_offset += 50
            
            # Save high-quality image
            img.save('test_image_high_quality.jpg', 'JPEG', quality=95)
            print("✅ Created high-quality test image")
            return True
            
        except ImportError:
            print("❌ PIL not installed, cannot create test image")
            return False
        except Exception as e:
            print(f"❌ Error creating test image: {e}")
            return False
    
    def submit_test_complaint(self, test_name, complaint_text, expected_category):
        """Submit a test complaint with image"""
        try:
            files = {
                'citizen_name': (None, f'Image Test {test_name}'),
                'contact_number': (None, '9876543210'),
                'address': (None, f'Image Test Address {test_name}'),
                'ward': (None, 'Ward 12'),
                'complaint_text': (None, complaint_text),
                'urgency': (None, 'High'),
                'image': (f'image_test_{test_name}.jpg', open('test_image_high_quality.jpg', 'rb'), 'image/jpeg')
            }
            
            response = requests.post(f"{self.base_url}/api/complaint/submit", files=files)
            
            if response.status_code == 200:
                result = response.json()
                return result
            else:
                print(f"❌ Submission failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error submitting complaint: {e}")
            return None
    
    def download_and_analyze_pdf(self, complaint_id, test_name):
        """Download PDF and analyze image content"""
        try:
            # Wait for PDF generation
            print("⏳ Waiting for PDF generation...")
            time.sleep(5)
            
            # Download PDF
            response = requests.get(f"{self.base_url}/api/complaint/{complaint_id}/pdf")
            
            if response.status_code == 200:
                pdf_size = len(response.content)
                pdf_filename = f"IMAGE_VISIBILITY_TEST_{test_name}_{complaint_id}.pdf"
                
                with open(pdf_filename, 'wb') as f:
                    f.write(response.content)
                
                # Analyze PDF content
                analysis = self.analyze_pdf_content(pdf_filename, pdf_size)
                
                return {
                    'filename': pdf_filename,
                    'size': pdf_size,
                    'size_kb': pdf_size / 1024,
                    'analysis': analysis
                }
            else:
                print(f"❌ PDF download failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error downloading PDF: {e}")
            return None
    
    def analyze_pdf_content(self, pdf_filename, pdf_size):
        """Analyze PDF content for image presence"""
        try:
            # Read PDF content as text
            with open(pdf_filename, 'rb') as f:
                content = f.read()
            
            # Check for image indicators
            image_indicators = [
                b'/Image',
                b'/Subtype /Image',
                b'/Width',
                b'/Height',
                b'JPEG',
                b'JPG',
                b'PNG'
            ]
            
            found_indicators = []
            for indicator in image_indicators:
                if indicator in content:
                    found_indicators.append(indicator.decode('utf-8', errors='ignore'))
            
            # Check for image metadata
            metadata_indicators = [
                b'Image File:',
                b'Successfully embedded',
                b'Dimensions:',
                b'File size:'
            ]
            
            found_metadata = []
            for indicator in metadata_indicators:
                if indicator in content:
                    found_metadata.append(indicator.decode('utf-8', errors='ignore'))
            
            return {
                'has_image_data': len(found_indicators) > 0,
                'image_indicators': found_indicators,
                'has_metadata': len(found_metadata) > 0,
                'metadata_indicators': found_metadata,
                'pdf_size': pdf_size,
                'content_length': len(content),
                'image_data_ratio': len(found_indicators) / len(image_indicators) * 100
            }
            
        except Exception as e:
            print(f"❌ Error analyzing PDF: {e}")
            return {
                'has_image_data': False,
                'error': str(e)
            }
    
    def test_image_visibility(self):
        """Test image visibility with multiple scenarios"""
        self.print_subheader("🖼️ IMAGE VISIBILITY TESTING")
        
        # Create test image
        if not self.create_test_image():
            print("❌ Cannot proceed without test image")
            return
        
        # Test scenarios
        test_scenarios = [
            {
                'name': 'Garbage',
                'text': 'Large pile of garbage not collected for 5 days at main market area',
                'expected_category': 'garbage'
            },
            {
                'name': 'Roads',
                'text': 'Major pothole on highway causing traffic congestion and accidents',
                'expected_category': 'roads'
            },
            {
                'name': 'Drainage',
                'text': 'Drainage system completely blocked causing water flooding in residential area',
                'expected_category': 'drainage'
            }
        ]
        
        for i, scenario in enumerate(test_scenarios, 1):
            print(f"\n🧪 Test {i}: {scenario['name']} Image Visibility")
            print("-"*60)
            print(f"📝 Complaint: {scenario['text']}")
            print(f"🎯 Expected Category: {scenario['expected_category']}")
            
            # Submit complaint
            result = self.submit_test_complaint(scenario['name'], scenario['text'], scenario['expected_category'])
            
            if result:
                print(f"✅ Complaint Submitted: {result['complaint_id']}")
                print(f"🎯 Predicted Category: {result['category']}")
                print(f"📊 Confidence: {result['confidence']:.2f}")
                
                # Download and analyze PDF
                pdf_result = self.download_and_analyze_pdf(result['complaint_id'], scenario['name'])
                
                if pdf_result:
                    print(f"📄 PDF Generated: {pdf_result['filename']}")
                    print(f"📏 PDF Size: {pdf_result['size_kb']:.1f} KB")
                    
                    analysis = pdf_result['analysis']
                    
                    print(f"\n🔍 PDF Analysis Results:")
                    print(f"   📊 Image Data Present: {'✅ YES' if analysis['has_image_data'] else '❌ NO'}")
                    print(f"   📈 Image Indicators Found: {len(analysis['image_indicators'])}/{len([b'/Image', b'/Subtype /Image', b'/Width', b'/Height', b'JPEG', b'JPG', b'PNG'])}")
                    print(f"   📋 Metadata Present: {'✅ YES' if analysis['has_metadata'] else '❌ NO'}")
                    print(f"   📏 Content Length: {analysis['content_length']:,} bytes")
                    print(f"   📊 Image Data Ratio: {analysis['image_data_ratio']:.1f}%")
                    
                    if analysis['has_image_data']:
                        print(f"   🎉 SUCCESS: Image data found in PDF")
                    else:
                        print(f"   ❌ ISSUE: No image data detected in PDF")
                    
                    # Show found indicators
                    if analysis['image_indicators']:
                        print(f"   📋 Found Indicators: {', '.join(analysis['image_indicators'])}")
                    
                    # Store result
                    self.test_results.append({
                        'test_name': scenario['name'],
                        'complaint_id': result['complaint_id'],
                        'pdf_filename': pdf_result['filename'],
                        'pdf_size': pdf_result['size_kb'],
                        'has_image_data': analysis['has_image_data'],
                        'image_indicators': len(analysis['image_indicators']),
                        'metadata_indicators': len(analysis['metadata_indicators']),
                        'classification_correct': result['category'] == scenario['expected_category']
                    })
                else:
                    print("❌ PDF generation failed")
            else:
                print("❌ Complaint submission failed")
            
            print("-"*60)
            time.sleep(2)  # Delay between tests
    
    def show_summary(self):
        """Show comprehensive test summary"""
        self.print_subheader("📊 IMAGE VISIBILITY SUMMARY")
        
        if not self.test_results:
            print("❌ No test results available")
            return
        
        print(f"{'Test':<12} {'PDF Size':<10} {'Image Data':<12} {'Indicators':<12} {'Classification':<15}")
        print("-"*70)
        
        total_tests = len(self.test_results)
        image_success = 0
        classification_success = 0
        total_size = 0
        
        for result in self.test_results:
            image_status = "✅ YES" if result['has_image_data'] else "❌ NO"
            class_status = "✅ CORRECT" if result['classification_correct'] else "❌ INCORRECT"
            
            print(f"{result['test_name']:<12} {result['pdf_size']:<10.1f} {image_status:<12} {result['image_indicators']:<12} {class_status:<15}")
            
            if result['has_image_data']:
                image_success += 1
            if result['classification_correct']:
                classification_success += 1
            total_size += result['pdf_size']
        
        print("-"*70)
        
        # Calculate statistics
        image_success_rate = (image_success / total_tests) * 100
        classification_success_rate = (classification_success / total_tests) * 100
        avg_pdf_size = total_size / total_tests
        
        print(f"\n📈 STATISTICS:")
        print(f"   Total Tests: {total_tests}")
        print(f"   Image Success Rate: {image_success_rate:.1f}% ({image_success}/{total_tests})")
        print(f"   Classification Success Rate: {classification_success_rate:.1f}% ({classification_success}/{total_tests})")
        print(f"   Average PDF Size: {avg_pdf_size:.1f} KB")
        
        # Verdict
        print(f"\n🎯 MULTIMODAL PROJECT STATUS:")
        if image_success_rate >= 80:
            print(f"   🎉 EXCELLENT: Images are properly embedded in PDF")
            print(f"   ✅ This is a TRUE MULTIMODAL AI project")
        elif image_success_rate >= 60:
            print(f"   ⚠️ GOOD: Images mostly embedded, some improvements needed")
            print(f"   🔧 This is MOSTLY a multimodal project")
        else:
            print(f"   ❌ POOR: Images not properly embedded in PDF")
            print(f"   🚨 This is NOT a multimodal project yet")
        
        print(f"\n📁 Generated PDF Files:")
        for result in self.test_results:
            if os.path.exists(result['pdf_filename']):
                print(f"   📄 {result['pdf_filename']} ({result['pdf_size']:.1f} KB)")
    
    def run_complete_test(self):
        """Run complete image visibility test"""
        self.print_header("🔍 IMAGE VISIBILITY TEST - MULTIMODAL AI VERIFICATION")
        
        print("👋 Welcome to the Image Visibility Test!")
        print("🎯 This test verifies that images are properly embedded in PDF reports.")
        print("🔍 This is CRITICAL for demonstrating a true multimodal AI project.")
        
        # Check backend
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            if response.status_code != 200:
                print("❌ Backend server not responding. Please start backend first.")
                print("💡 Run: cd backend && python -c \"from api.main import app; import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8002)\"")
                return
        except Exception:
            print("❌ Backend server not running. Please start backend first.")
            print("💡 Run: cd backend && python -c \"from api.main import app; import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8002)\"")
            return
        
        print("✅ Backend server is running. Starting image visibility test...")
        
        # Run tests
        self.test_image_visibility()
        self.show_summary()
        
        self.print_header("🎉 IMAGE VISIBILITY TEST COMPLETE!")
        
        print("🚀 Image visibility testing complete!")
        print("💼 This demonstrates the multimodal capabilities of your AI system.")
        print("📄 Check the generated PDF files to verify image visibility.")
        print("🎯 High image success rate = TRUE multimodal AI project!")
        
        print(f"\n📞 Next Steps:")
        print("   1. Review generated PDF files")
        print("   2. Verify images are visible in different PDF viewers")
        print("   3. Test with Adobe Reader, Chrome, Firefox")
        print("   4. Show to recruiters with confidence!")

if __name__ == "__main__":
    test = ImageVisibilityTest()
    test.run_complete_test()
