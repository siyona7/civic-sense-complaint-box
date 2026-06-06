#!/usr/bin/env python3
"""
Test Backend Import
"""

import sys
import os

# Add backend to path
backend_path = os.path.join(os.getcwd(), 'backend')
sys.path.insert(0, backend_path)

try:
    print("Testing backend imports...")
    
    # Test PDF generator import
    from utils.pdf_generator import PDFGenerator
    print("✅ PDF Generator imported successfully")
    
    # Test model trainer import
    from training.train_model_simple import SimpleModelTrainer
    print("✅ Model Trainer imported successfully")
    
    # Test main API import
    from api.main import app
    print("✅ FastAPI app imported successfully")
    
    print("🎉 All backend imports successful!")
    
    # Test PDF generator functionality
    generator = PDFGenerator()
    print("✅ PDF Generator instantiated successfully")
    
    # Test model trainer
    trainer = SimpleModelTrainer()
    print("✅ Model Trainer instantiated successfully")
    
    # Test FastAPI app
    print(f"✅ FastAPI app: {app.title}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
