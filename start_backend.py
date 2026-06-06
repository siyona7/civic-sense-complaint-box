#!/usr/bin/env python3
"""
Backend Startup Script
"""

import sys
import os
import uvicorn

# Add backend to path
backend_path = os.path.join(os.getcwd(), 'backend')
sys.path.insert(0, backend_path)

try:
    print("🚀 Starting Backend Server...")
    
    # Import the app
    from api.main import app
    
    print("✅ FastAPI app imported successfully")
    print(f"📋 App Title: {app.title}")
    print(f"📋 App Version: {app.version}")
    print(f"📋 App Description: {app.description}")
    
    # Start the server
    print("🌐 Starting server on http://127.0.0.1:8002")
    print("📚 API Docs: http://127.0.0.1:8002/docs")
    print("🔄 Health Check: http://127.0.0.1:8002/api/health")
    print("="*60)
    
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8002,
        reload=False,
        log_level="info"
    )
    
except Exception as e:
    print(f"❌ Error starting backend: {e}")
    import traceback
    traceback.print_exc()
