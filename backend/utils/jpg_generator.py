#!/usr/bin/env python3
"""
JPG Report Generator - Create JPG reports with complaint details and image
"""

import os
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

class JPGReportGenerator:
    def __init__(self):
        self.setup_fonts()
    
    def setup_fonts(self):
        """Setup fonts for text rendering"""
        try:
            # Try to use system fonts
            self.title_font = ImageFont.truetype("arial.ttf", 24)
            self.header_font = ImageFont.truetype("arial.ttf", 18)
            self.normal_font = ImageFont.truetype("arial.ttf", 14)
            self.small_font = ImageFont.truetype("arial.ttf", 12)
        except:
            # Fallback to default fonts
            self.title_font = ImageFont.load_default()
            self.header_font = ImageFont.load_default()
            self.normal_font = ImageFont.load_default()
            self.small_font = ImageFont.load_default()
    
    def generate_complaint_report(self, complaint_data, output_path):
        """Generate JPG report for a complaint"""
        
        print(f"JPG Generator - Creating report for {complaint_data['complaint_id']}")
        
        # Create image canvas
        img_width, img_height = 800, 1200
        img = Image.new('RGB', (img_width, img_height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Title section
        self.add_title(draw, complaint_data)
        
        # Complaint details
        self.add_complaint_details(draw, complaint_data)
        
        # AI classification results
        self.add_classification_results(draw, complaint_data)
        
        # Add complaint image if available
        if complaint_data.get('image_path'):
            self.add_complaint_image(draw, complaint_data['image_path'], complaint_data)
        
        # Footer
        self.add_footer(draw)
        
        # Save the report
        img.save(output_path, 'JPEG', quality=95)
        print(f"JPG Generator - Report saved: {output_path}")
    
    def add_title(self, draw, complaint_data):
        """Add title section"""
        y_pos = 30
        
        # Main title
        title_text = "CIVIC COMPLAINT REPORT"
        bbox = draw.textbbox((0, 0), title_text, font=self.title_font)
        title_width = bbox[2] - bbox[0]
        title_x = (800 - title_width) // 2
        
        draw.text((title_x, y_pos), title_text, fill='navy', font=self.title_font)
        
        # Subtitle
        y_pos += 40
        subtitle_text = "Municipal Corporation - Complaint Management System"
        bbox = draw.textbbox((0, 0), subtitle_text, font=self.normal_font)
        subtitle_width = bbox[2] - bbox[0]
        subtitle_x = (800 - subtitle_width) // 2
        
        draw.text((subtitle_x, y_pos), subtitle_text, fill='gray', font=self.normal_font)
    
    def add_complaint_details(self, draw, complaint_data):
        """Add complaint details section"""
        y_pos = 100
        
        # Section header
        draw.text((50, y_pos), "COMPLAINT DETAILS", fill='darkblue', font=self.header_font)
        y_pos += 35
        
        # Details
        details = [
            f"Complaint ID: {complaint_data['complaint_id']}",
            f"Date & Time: {self.format_datetime(complaint_data['timestamp'])}",
            f"Citizen Name: {complaint_data['citizen_name']}",
            f"Contact Number: {complaint_data['contact_number']}",
            f"Address: {complaint_data['address']}",
            f"Ward: {complaint_data['ward']}",
            f"Urgency Level: {complaint_data['urgency']}",
            f"Current Status: {complaint_data['status']}"
        ]
        
        for detail in details:
            draw.text((50, y_pos), detail, fill='black', font=self.normal_font)
            y_pos += 25
        
        # Complaint description
        y_pos += 20
        draw.text((50, y_pos), "COMPLAINT DESCRIPTION", fill='darkblue', font=self.header_font)
        y_pos += 35
        
        # Word wrap for long text
        description = complaint_data['complaint_text']
        lines = self.wrap_text(description, 700, self.normal_font)
        
        for line in lines:
            draw.text((50, y_pos), line, fill='black', font=self.normal_font)
            y_pos += 20
    
    def add_classification_results(self, draw, complaint_data):
        """Add AI classification results"""
        y_pos = 450
        
        # Section header
        draw.text((50, y_pos), "AI CLASSIFICATION RESULTS", fill='darkgreen', font=self.header_font)
        y_pos += 35
        
        # Classification details
        details = [
            f"Predicted Category: {complaint_data['category'].upper()}",
            f"Assigned Department: {complaint_data['department']}",
            f"Confidence Level: {complaint_data['confidence']:.2%}",
            "Classification Method: Multimodal AI (Text + Image Analysis)"
        ]
        
        for detail in details:
            draw.text((50, y_pos), detail, fill='black', font=self.normal_font)
            y_pos += 25
    
    def add_complaint_image(self, draw, image_path, complaint_data):
        """Add complaint image to JPG report"""
        y_pos = 650
        
        # Section header
        draw.text((50, y_pos), "ATTACHED IMAGE", fill='darkred', font=self.header_font)
        y_pos += 35
        
        try:
            print(f"JPG Generator - Adding image: {image_path}")
            
            if os.path.exists(image_path):
                # Load and resize uploaded image
                uploaded_img = Image.open(image_path)
                
                # Resize to fit in report
                max_width, max_height = 300, 200
                uploaded_img.thumbnail((max_width, max_height))
                
                # Calculate position to center the image
                img_width, img_height = uploaded_img.size
                img_x = (800 - img_width) // 2
                
                # Create a new image to paste onto
                report_img = Image.new('RGB', (800, 1200), color='white')
                report_draw = ImageDraw.Draw(report_img)
                
                # Paste the image
                report_img.paste(uploaded_img, (img_x, y_pos))
                
                # Add image info
                y_pos += img_height + 20
                file_size = os.path.getsize(image_path)
                info_text = f"Image File: {os.path.basename(image_path)} ({file_size:,} bytes)"
                report_draw.text((50, y_pos), info_text, fill='black', font=self.small_font)
                
                print(f"JPG Generator - Image added successfully")
                
                # Update the main image
                return report_img
            else:
                error_text = f"[Image not found: {image_path}]"
                draw.text((50, y_pos), error_text, fill='red', font=self.normal_font)
                
        except Exception as e:
            print(f"JPG Generator - Error adding image: {e}")
            error_text = f"[Image Error: {str(e)}]"
            draw.text((50, y_pos), error_text, fill='red', font=self.normal_font)
        
        return img
    
    def add_footer(self, draw):
        """Add footer to the report"""
        y_pos = 1100
        
        # Line
        draw.line([(50, y_pos), (750, y_pos)], fill='gray', width=2)
        y_pos += 20
        
        # Footer text
        footer_text = f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
        draw.text((50, y_pos), footer_text, fill='gray', font=self.small_font)
        y_pos += 20
        
        footer_text2 = "Municipal Corporation - Complaint Management System"
        draw.text((50, y_pos), footer_text2, fill='gray', font=self.small_font)
    
    def wrap_text(self, text, max_width, font):
        """Wrap text to fit within max_width"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            bbox = font.getbbox(test_line)
            line_width = bbox[2] - bbox[0]
            
            if line_width <= max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines
    
    def format_datetime(self, timestamp):
        """Format timestamp for display"""
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            return dt.strftime('%B %d, %Y at %I:%M %p')
        except:
            return timestamp
