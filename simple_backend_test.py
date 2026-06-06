#!/usr/bin/env python3
"""
Simple Backend Test
"""

import sys
import os

# Add backend to path
backend_path = os.path.join(os.getcwd(), 'backend')
sys.path.insert(0, backend_path)

try:
    print("Testing backend imports...")
    
    # Test imports
    from api.main import app
    print("✅ FastAPI app imported successfully")
    
    # Test app
    print(f"✅ App title: {app.title}")
    print(f"✅ App version: {app.version}")
    
    # Test simple server
    import uvicorn
    print("✅ Uvicorn imported successfully")
    
    print("🚀 Starting simple server...")
    uvicorn.run(app, host='127.0.0.1', port=8002, log_level="info")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
