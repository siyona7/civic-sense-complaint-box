#!/usr/bin/env python3
"""
Check the actual text content of PDF to see what's happening
"""

import os
from pathlib import Path

def check_pdf_text():
    """Extract and check PDF text content"""
    
    print("🔍 CHECKING PDF TEXT CONTENT")
    print("=" * 50)
    
    # Find PDFs
    pdfs = list(Path(".").glob("*.pdf"))
    if not pdfs:
        print("❌ No PDFs found")
        return
    
    # Check the most recent PDF
    latest_pdf = max(pdfs, key=lambda x: x.stat().st_mtime)
    print(f"📄 Analyzing: {latest_pdf.name}")
    
    try:
        # Try to read PDF as text to see content
        with open(latest_pdf, 'rb') as f:
            content = f.read()
        
        # Look for specific text patterns
        content_str = content.decode('latin-1', errors='ignore')
        
        print("\n📝 LOOKING FOR TEXT PATTERNS:")
        
        # Check for image section
        if "ATTACHED IMAGE" in content_str:
            print("✅ Found 'ATTACHED IMAGE' section")
        else:
            print("❌ 'ATTACHED IMAGE' section NOT found")
        
        # Check for image error
        if "Image Error:" in content_str:
            print("❌ Found 'Image Error:' message")
        else:
            print("✅ No 'Image Error:' message found")
        
        # Check for no image message
        if "No image available" in content_str:
            print("❌ Found 'No image available' message")
        else:
            print("✅ No 'No image available' message found")
        
        # Check for debug messages
        if "Debug:" in content_str:
            print("🔍 Found debug messages in PDF")
            # Extract debug info
            lines = content_str.split('\n')
            for line in lines:
                if "Debug:" in line:
                    print(f"   {line.strip()}")
        
        # Look for image file references
        image_refs = []
        if ".jpg" in content_str.lower():
            image_refs.append("JPG reference found")
        if ".png" in content_str.lower():
            image_refs.append("PNG reference found")
        
        if image_refs:
            print(f"✅ Image file references: {image_refs}")
        else:
            print("❌ No image file references found")
        
        # Check PDF structure
        if "stream" in content_str.lower():
            print("✅ PDF contains image stream data")
        else:
            print("❌ No image stream data found")
        
        print(f"\n📊 CONTENT ANALYSIS:")
        print(f"• Total content length: {len(content_str):,} characters")
        print(f"• Contains 'ATTACHED IMAGE': {'Yes' if 'ATTACHED IMAGE' in content_str else 'No'}")
        print(f"• Contains image stream: {'Yes' if 'stream' in content_str.lower() else 'No'}")
        print(f"• Contains image refs: {'Yes' if image_refs else 'No'}")
        
    except Exception as e:
        print(f"❌ Error analyzing PDF: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 ANALYSIS COMPLETE!")
    
    print("\n💡 RECOMMENDATIONS:")
    print("1. If 'ATTACHED IMAGE' found but not visible:")
    print("   - PDF viewer issue (try Adobe Reader)")
    print("   - Image might be at end of document")
    print("2. If no 'ATTACHED IMAGE' found:")
    print("   - Image processing failed")
    print("   - Check backend debug output")
    print("3. If image stream found:")
    print("   - Image data is in PDF")
    print("   - Should be displayable")

if __name__ == "__main__":
    check_pdf_text()
