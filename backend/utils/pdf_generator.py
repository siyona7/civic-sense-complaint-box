"""
PDF Generator for Civic Complaint Reports
Creates official-looking PDF reports for submitted complaints
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime
import os
from PIL import Image as PILImage, ImageDraw, ImageFont
from pathlib import Path

class PDFGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self.setup_custom_styles()
    
    def setup_custom_styles(self):
        """Setup custom styles for the PDF"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.darkblue
        ))
        
        # Header style
        self.styles.add(ParagraphStyle(
            name='HeaderStyle',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=12,
            textColor=colors.darkblue
        ))
        
        # Normal justified style
        self.styles.add(ParagraphStyle(
            name='Justified',
            parent=self.styles['Normal'],
            alignment=TA_JUSTIFY,
            fontSize=11
        ))
        
        # Bold style
        self.styles.add(ParagraphStyle(
            name='BoldNormal',
            parent=self.styles['Normal'],
            fontSize=11,
            fontName='Helvetica-Bold'
        ))
        
        # Small style
        self.styles.add(ParagraphStyle(
            name='Small',
            parent=self.styles['Normal'],
            fontSize=9
        ))
    
    def generate_complaint_report(self, complaint_data, output_path):
        """Generate comprehensive PDF report for a complaint with multiple images"""
        
        print(f"PDF Generator - Creating report for {complaint_data['complaint_id']}")
        
        # Create PDF document
        doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # Build story
        story = []
        
        # Title section
        self.add_header(story)
        
        # Complaint details
        self.add_complaint_details(story, complaint_data)
        
        # AI classification results
        self.add_classification_results(story, complaint_data)
        
        # Add probability distribution if available
        if 'all_probabilities' in complaint_data:
            story.append(Paragraph("CLASSIFICATION PROBABILITY DISTRIBUTION", self.styles['HeaderStyle']))
            
            prob_data = [["Category", "Probability"]]
            for category, prob in complaint_data['all_probabilities'].items():
                prob_data.append([category.upper(), f"{prob:.2%}"])
            
            prob_table = Table(prob_data, colWidths=[2*inch, 1.5*inch])
            prob_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4)
            ]))
            
            story.append(prob_table)
            story.append(Spacer(1, 20))
        
        # Add multiple images (NEW FEATURE)
        if complaint_data.get('image_paths'):
            self.add_complaint_images(story, complaint_data['image_paths'])
        elif complaint_data.get('image_path'):  # Backward compatibility
            self.add_complaint_image(story, complaint_data['image_path'])
        
        # Official note
        self.add_official_note(story)
        
        # Footer
        self.add_footer(story)
        
        # Build PDF
        doc.build(story)
        
        print(f"PDF Generator - Report saved: {output_path}")
    
    def add_header(self, story):
        """Add document header"""
        # Title
        title = Paragraph("CIVIC COMPLAINT REPORT", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Government header
        header_data = [
            ["MUNICIPAL CORPORATION", "COMPLAINT MANAGEMENT SYSTEM"],
            ["Department of Civic Services", "Automated Classification System"]
        ]
        
        header_table = Table(header_data, colWidths=[3*inch, 3*inch])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(header_table)
        story.append(Spacer(1, 20))
    
    def add_complaint_details(self, story, data):
        """Add complaint details section"""
        story.append(Paragraph("COMPLAINT DETAILS", self.styles['HeaderStyle']))
        
        # Create details table
        details_data = [
            ["Complaint ID:", data['complaint_id']],
            ["Date & Time:", self.format_datetime(data['timestamp'])],
            ["Citizen Name:", data['citizen_name']],
            ["Contact Number:", data['contact_number']],
            ["Address:", data['address']],
            ["Ward:", data['ward']],
            ["Urgency Level:", data['urgency']],
            ["Current Status:", data['status']]
        ]
        
        details_table = Table(details_data, colWidths=[1.5*inch, 4*inch])
        details_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6)
        ]))
        
        story.append(details_table)
        story.append(Spacer(1, 20))
        
        # Add complaint description
        story.append(Paragraph("COMPLAINT DESCRIPTION", self.styles['HeaderStyle']))
        complaint_text = Paragraph(data['complaint_text'], self.styles['Justified'])
        story.append(complaint_text)
        story.append(Spacer(1, 20))
    
    def add_classification_results(self, story, data):
        """Add AI classification results"""
        story.append(Paragraph("AI CLASSIFICATION RESULTS", self.styles['HeaderStyle']))
        
        # Classification details
        classification_data = [
            ["Predicted Category:", data['category'].upper()],
            ["Assigned Department:", data['department']],
            ["Confidence Level:", f"{data['confidence']:.2%}"],
            ["Classification Method:", "Multimodal AI (Text + Image Analysis)"]
        ]
        
        classification_table = Table(classification_data, colWidths=[1.8*inch, 3.7*inch])
        classification_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgreen),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6)
        ]))
        
        story.append(classification_table)
        story.append(Spacer(1, 20))
        
        # Add probability distribution if available
        if 'all_probabilities' in data:
            story.append(Paragraph("CLASSIFICATION PROBABILITY DISTRIBUTION", self.styles['HeaderStyle']))
            
            prob_data = [["Category", "Probability"]]
            for category, prob in data['all_probabilities'].items():
                prob_data.append([category.upper(), f"{prob:.2%}"])
            
            prob_table = Table(prob_data, colWidths=[2*inch, 1.5*inch])
            prob_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4)
            ]))
    
    def add_complaint_images(self, story, image_paths):
        """Add multiple complaint images to report with guaranteed visibility"""
        if not image_paths:
            return
        
        # Add images section header
        story.append(Paragraph(f"ATTACHED IMAGES ({len(image_paths)} files)", self.styles['HeaderStyle']))
        story.append(Spacer(1, 12))
        
        # Add each image with multiple approaches
        for i, image_path in enumerate(image_paths):
            try:
                print(f"PDF Image Loading - Image {i+1}: {image_path}")
                print(f"PDF Image Loading - File exists: {os.path.exists(image_path)}")
                
                if not os.path.exists(image_path):
                    error_text = Paragraph(f"[Image {i+1} not found - Path: {image_path}]", self.styles['Normal'])
                    story.append(error_text)
                    story.append(Spacer(1, 20))
                    continue
                
                # Get file size
                file_size = os.path.getsize(image_path)
                print(f"PDF Image Loading - File size: {file_size} bytes")
                
                # Add image info
                info_text = Paragraph(f"Image {i+1}: {os.path.basename(image_path)} ({file_size:,} bytes)", self.styles['Normal'])
                story.append(info_text)
                story.append(Spacer(1, 8))
                
                # Add image with multiple approaches for maximum compatibility
                try:
                    # Method 1: Direct image with explicit dimensions
                    print(f"PDF Image Loading - Image {i+1} Method 1: Direct image embedding")
                    
                    # Get image dimensions
                    from PIL import Image as PILImage
                    pil_img = PILImage.open(image_path)
                    img_width, img_height = pil_img.size
                    
                    print(f"PDF Image Loading - Image {i+1} Original dimensions: {img_width}x{img_height}")
                    
                    # Calculate optimal size for PDF (max 4 inches width for multiple images)
                    max_width = 4*inch
                    aspect_ratio = img_height / img_width
                    optimal_width = min(max_width, img_width)
                    optimal_height = optimal_width * aspect_ratio
                    
                    print(f"PDF Image Loading - Image {i+1} Optimal size: {optimal_width/inch:.2f}x{optimal_height/inch:.2f} inches")
                    
                    # Create ReportLab Image with explicit dimensions
                    img = Image(image_path, width=optimal_width, height=optimal_height)
                    img.hAlign = 'CENTER'
                    img.vAlign = 'MIDDLE'
                    
                    # Add image with spacing
                    story.append(Spacer(1, 10))
                    story.append(img)
                    story.append(Spacer(1, 15))
                    
                    # Method 2: Add image as table cell for better positioning
                    print(f"PDF Image Loading - Image {i+1} Method 2: Table-based embedding")
                    
                    # Create a table with the image
                    img_table_data = [[img]]
                    img_table = Table(img_table_data, colWidths=[5*inch])
                    img_table.setStyle(TableStyle([
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                        ('LEFTPADDING', (0, 0), (-1, -1), 12),
                        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
                        ('TOPPADDING', (0, 0), (-1, -1), 12),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                    ]))
                    
                    story.append(img_table)
                    story.append(Spacer(1, 15))
                    
                    # Method 3: Add image with KeepTogether for better rendering
                    print(f"PDF Image Loading - Image {i+1} Method 3: KeepTogether wrapper")
                    
                    from reportlab.platypus import KeepTogether
                    
                    # Create a KeepTogether block with image
                    keep_together = KeepTogether([
                        Paragraph(f"Image {i+1} Details:", self.styles['Normal']),
                        Spacer(1, 6),
                        img,
                        Spacer(1, 6),
                        Paragraph(f"Dimensions: {img_width}x{img_height} pixels", self.styles['Small']),
                        Paragraph(f"File size: {file_size:,} bytes", self.styles['Small']),
                    ])
                    
                    story.append(keep_together)
                    story.append(Spacer(1, 20))
                    
                    # Add success message
                    success_text = Paragraph(f"[✅ Image {i+1} successfully embedded using 3 methods: {os.path.basename(image_path)}]", self.styles['Normal'])
                    story.append(success_text)
                    story.append(Spacer(1, 10))
                    
                    print(f"PDF Image Loading - Image {i+1} Successfully added using multiple methods")
                    
                except Exception as img_error:
                    print(f"PDF Image Loading - Image {i+1} error: {img_error}")
                    print(f"PDF Image Loading - Image {i+1} Error type: {type(img_error)}")
                    
                    # Add detailed error information
                    error_text = Paragraph(f"[Image {i+1} Display Error: {str(img_error)}]", self.styles['Normal'])
                    story.append(error_text)
                    
                    # Add troubleshooting information
                    troubleshooting_text = Paragraph(f"[Image {i+1} Troubleshooting: Check image format and path]", self.styles['Small'])
                    story.append(troubleshooting_text)
                
                # Add separator between images
                if i < len(image_paths) - 1:
                    story.append(Spacer(1, 10))
                    separator = Paragraph("=" * 50, self.styles['Normal'])
                    story.append(separator)
                    story.append(Spacer(1, 10))
                
            except Exception as e:
                print(f"PDF Image Loading - Image {i+1} General error: {e}")
                print(f"PDF Image Loading - Image {i+1} Error type: {type(e)}")
                
                error_text = Paragraph(f"[Image {i+1} Processing Error: {str(e)}]", self.styles['Normal'])
                story.append(error_text)
                story.append(Spacer(1, 20))
    
    def add_complaint_image(self, story, image_path):
        """Legacy method for backward compatibility - redirects to multiple images"""
        if image_path:
            self.add_complaint_images(story, [image_path])
    
    def add_official_note(self, story):
        """Add official note and action timeline"""
        story.append(Paragraph("OFFICIAL NOTE", self.styles['HeaderStyle']))
        
        note_text = """
        <b>Action will be taken within the next 2 working days.</b><br/><br/>
        This complaint has been automatically classified using our AI system. 
        The assigned department will review the complaint and take appropriate action. 
        You will be notified once the complaint is resolved.<br/><br/>
        For any queries, please contact the Municipal Corporation helpline.
        """
        
        note_paragraph = Paragraph(note_text, self.styles['Justified'])
        story.append(note_paragraph)
        story.append(Spacer(1, 20))
    
    def add_footer(self, story):
        """Add document footer"""
        story.append(Spacer(1, 30))
        
        # Footer information
        footer_text = f"""
        <br/><br/>
        <center><b>This is a system-generated document.</b></center>
        <center>Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</center>
        <center>Municipal Corporation - Complaint Management System</center>
        <center>For official use only</center>
        """
        
        footer_paragraph = Paragraph(footer_text, self.styles['Normal'])
        story.append(footer_paragraph)
    
    def format_datetime(self, timestamp):
        """Format timestamp for display"""
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            return dt.strftime('%B %d, %Y at %I:%M %p')
        except:
            return timestamp
    
    def generate_summary_report(self, complaints_data, output_path):
        """Generate a summary report of multiple complaints"""
        doc = SimpleDocTemplate(output_path, pagesize=A4)
        story = []
        
        # Add title
        title = Paragraph("COMPLAINTS SUMMARY REPORT", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Add summary statistics
        total_complaints = len(complaints_data)
        pending = len([c for c in complaints_data if c.get('status') == 'Pending'])
        completed = len([c for c in complaints_data if c.get('status') == 'Completed'])
        
        summary_data = [
            ["Total Complaints:", str(total_complaints)],
            ["Pending:", str(pending)],
            ["Completed:", str(completed)],
            ["Completion Rate:", f"{(completed/total_complaints*100):.1f}%" if total_complaints > 0 else "0%"]
        ]
        
        summary_table = Table(summary_data, colWidths=[2*inch, 2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 20))
        
        # Add complaints table
        story.append(Paragraph("COMPLAINTS LIST", self.styles['HeaderStyle']))
        
        complaints_table_data = [["ID", "Category", "Status", "Date"]]
        
        for complaint in complaints_data[:20]:  # Limit to 20 complaints
            complaints_table_data.append([
                complaint['complaint_id'][:15] + "...",
                complaint.get('category', 'N/A'),
                complaint.get('status', 'N/A'),
                self.format_datetime(complaint.get('timestamp', 'N/A'))[:10]
            ])
        
        complaints_table = Table(complaints_table_data, colWidths=[1.5*inch, 1.5*inch, 1*inch, 1.5*inch])
        complaints_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 4),
            ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3)
        ]))
        
        story.append(complaints_table)
        
        # Build PDF
        doc.build(story)
