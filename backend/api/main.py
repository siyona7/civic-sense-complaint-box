"""
FastAPI Backend for Multimodal Civic Complaint System
Provides RESTful API endpoints for complaint submission and processing
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List
import os
import sys
import json
from pathlib import Path
from datetime import datetime
import uuid
import time

# Add parent directories to path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
training_dir = os.path.join(parent_dir, 'training')
sys.path.append(parent_dir)
sys.path.append(training_dir)

from training.train_model_simple import SimpleModelTrainer
# Import PDF generator
from utils.pdf_generator import PDFGenerator

# Initialize FastAPI app
app = FastAPI(
    title="Multimodal Civic Complaint API",
    description="API for classifying and managing civic complaints using text and images",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model and PDF generator
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, '..', 'saved_models')
os.chdir(current_dir)

model_trainer = SimpleModelTrainer()
model_trainer.model_save_path = Path(model_path)
pdf_generator = PDFGenerator()

# Load trained models
try:
    model_trainer.load_model()
    print("Models loaded successfully")
except Exception as e:
    print(f"Error loading models: {e}")
    print("Please train the model first using: python backend/training/train_model_simple.py")

# Data storage (in production, use a proper database)
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.dirname(current_dir)
COMPLAINTS_DB = os.path.join(backend_dir, "complaints_database.json")
UPLOAD_DIR = os.path.join(backend_dir, "uploads")
UPLOAD_DIR = Path(UPLOAD_DIR)
UPLOAD_DIR.mkdir(exist_ok=True)
print(f"Upload directory: {UPLOAD_DIR}")
print(f"Upload directory exists: {UPLOAD_DIR.exists()}")

# Pydantic models
class ComplaintRequest(BaseModel):
    citizen_name: str
    contact_number: str
    address: str
    ward: str
    complaint_text: str
    urgency: str = "Medium"

class ComplaintResponse(BaseModel):
    complaint_id: str
    status: str
    category: str
    department: str
    confidence: float
    message: str
    timestamp: str
    image_path: Optional[str] = None

class StatusUpdate(BaseModel):
    status: str  # "Pending" or "Completed"

# Utility functions
def load_complaints():
    """Load complaints from database"""
    if os.path.exists(COMPLAINTS_DB):
        with open(COMPLAINTS_DB, 'r') as f:
            return json.load(f)
    return []

def save_complaints(complaints):
    """Save complaints to database"""
    with open(COMPLAINTS_DB, 'w') as f:
        json.dump(complaints, f, indent=2)

def generate_complaint_id():
    """Generate unique complaint ID"""
    return f"COMP_{datetime.now().strftime('%Y%m%d')}_{str(uuid.uuid4())[:8].upper()}"

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint - redirects to frontend or serves API info"""
    return {
        "message": "Multimodal Civic Complaint API",
        "version": "1.0.0",
        "status": "Active",
        "frontend_url": "http://localhost:3000",
        "api_docs": "http://localhost:8000/docs"
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "Healthy",
        "model_loaded": model_trainer.multimodal_classifier is not None,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/categories")
async def get_categories():
    """Get available complaint categories and departments"""
    return {
        "categories": model_trainer.categories,
        "departments": model_trainer.departments
    }

@app.post("/api/complaint/submit", response_model=ComplaintResponse)
async def submit_complaint(
    background_tasks: BackgroundTasks,
    citizen_name: str = Form(...),
    contact_number: str = Form(...),
    address: str = Form(...),
    ward: str = Form(...),
    complaint_text: str = Form(...),
    urgency: str = Form("Medium"),
    images: List[UploadFile] = File([])
):
    """Submit a new complaint with multiple images"""
    try:
        print(f"=== COMPLAINT SUBMISSION DEBUG ===")
        print(f"Citizen Name: {citizen_name}")
        print(f"Contact: {contact_number}")
        print(f"Address: {address}")
        print(f"Ward: {ward}")
        print(f"Complaint Text: {complaint_text}")
        print(f"Urgency: {urgency}")
        print(f"Images: {len(images)} files uploaded")
        
        # Generate complaint ID
        complaint_id = generate_complaint_id()
        print(f"Generated ID: {complaint_id}")
        
        # Save multiple images
        image_paths = []
        for i, image in enumerate(images):
            if image and image.filename:
                print(f"Processing image {i+1}: {image.filename}")
                print(f"Content type: {image.content_type}")
                print(f"File size: {len(await image.read()):,} bytes")
                
                # Reset file pointer
                await image.seek(0)
                
                # Validate file type (allow any type)
                file_extension = os.path.splitext(image.filename)[1].lower()
                if not file_extension:
                    print(f"Skipping image {i+1}: No file extension")
                    continue
                
                # Generate unique filename
                timestamp = int(time.time())
                safe_filename = f"{complaint_id}_img_{i+1}_{timestamp}{file_extension}"
                image_path = os.path.join(backend_dir, "uploads", safe_filename)
                
                # Save file (no size limit)
                content = await image.read()
                with open(image_path, "wb") as buffer:
                    buffer.write(content)
                
                image_paths.append(image_path)
                print(f"Saved image {i+1}: {safe_filename} ({len(content):,} bytes)")
        
        # AI Classification (use first image for classification)
        primary_image_path = image_paths[0] if image_paths else None
        prediction = model_trainer.predict(complaint_text, primary_image_path)
        
        # Create complaint record
        complaint_record = {
            "complaint_id": complaint_id,
            "citizen_name": citizen_name,
            "contact_number": contact_number,
            "address": address,
            "ward": ward,
            "complaint_text": complaint_text,
            "urgency": urgency,
            "image_paths": image_paths,  # Store all image paths
            "category": prediction['category'],
            "department": model_trainer.departments.get(prediction['category'], "Unknown Department"),
            "confidence": prediction['confidence'],
            "all_probabilities": prediction['all_probabilities'],
            "status": "Pending",
            "timestamp": datetime.now().isoformat()
        }
        
        # Store complaint
        complaints = load_complaints()
        complaints.append(complaint_record)
        save_complaints(complaints)
        
        # Generate PDF report in background
        background_tasks.add_task(
            generate_pdf_report, 
            complaint_record
        )
        
        print("=== MULTIMODAL COMPLAINT SUBMISSION DEBUG ===")
        print(f"Complaint ID: {complaint_id}")
        print(f"Images uploaded: {len(image_paths)}")
        for i, path in enumerate(image_paths):
            file_size = os.path.getsize(path)
            print(f"  Image {i+1}: {path} ({file_size:,} bytes)")
        print(f"Category: {prediction['category']}")
        print(f"Department: {model_trainer.departments.get(prediction['category'], 'Unknown Department')}")
        print(f"Confidence: {prediction['confidence']}")
        print("==========================================")
        
        return ComplaintResponse(
            complaint_id=complaint_id,
            citizen_name=citizen_name,
            contact_number=contact_number,
            address=address,
            ward=ward,
            complaint_text=complaint_text,
            urgency=urgency,
            category=prediction['category'],
            department=model_trainer.departments.get(prediction['category'], "Unknown Department"),
            confidence=prediction['confidence'],
            all_probabilities=prediction['all_probabilities'],
            status="Pending",
            timestamp=complaint_record['timestamp'],
            image_path=primary_image_path,  # Keep for backward compatibility
            message="Complaint submitted successfully"
        )
        
    except Exception as e:
        print(f"Error submitting complaint: {e}")
        raise HTTPException(status_code=500, detail=f"Error submitting complaint: {str(e)}")

@app.delete("/api/complaint/{complaint_id}")
async def delete_complaint(complaint_id: str):
    """Delete a complaint by ID"""
    try:
        complaints = load_complaints()
        
        # Find and remove the complaint
        original_length = len(complaints)
        complaints = [c for c in complaints if c['complaint_id'] != complaint_id]
        
        if len(complaints) == original_length:
            raise HTTPException(status_code=404, detail="Complaint not found")
        
        # Save updated complaints list
        save_complaints(complaints)
        
        # Delete associated PDF if exists
        pdf_path = Path(os.path.join(backend_dir, "reports")) / f"{complaint_id}_report.pdf"
        if pdf_path.exists():
            pdf_path.unlink()
        
        # Delete associated image if exists
        for complaint in complaints:
            if complaint.get('image_path'):
                image_path = Path(complaint['image_path'])
                if image_path.exists():
                    image_path.unlink()
        
        return {"message": f"Complaint {complaint_id} deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting complaint: {str(e)}")

@app.get("/api/complaint/{complaint_id}")
async def get_complaint(complaint_id: str):
    """Get complaint details by ID"""
    complaints = load_complaints()
    
    for complaint in complaints:
        if complaint['complaint_id'] == complaint_id:
            return complaint
    
    raise HTTPException(status_code=404, detail="Complaint not found")

@app.put("/api/complaint/{complaint_id}/status")
async def update_complaint_status(complaint_id: str, status_update: StatusUpdate):
    """Update complaint status"""
    if status_update.status not in ["Pending", "Completed"]:
        raise HTTPException(status_code=400, detail="Invalid status. Must be 'Pending' or 'Completed'")
    
    complaints = load_complaints()
    
    for i, complaint in enumerate(complaints):
        if complaint['complaint_id'] == complaint_id:
            complaints[i]['status'] = status_update.status
            complaints[i]['updated_timestamp'] = datetime.now().isoformat()
            save_complaints(complaints)
            return {"message": f"Complaint {complaint_id} status updated to {status_update.status}"}
    
    raise HTTPException(status_code=404, detail="Complaint not found")

@app.get("/api/complaint/{complaint_id}/pdf")
async def download_pdf_report(complaint_id: str):
    """Download PDF report for a complaint"""
    pdf_path = Path(os.path.join(backend_dir, "reports")) / f"{complaint_id}_report.pdf"
    
    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="PDF report not found")
    
    return FileResponse(
        path=str(pdf_path),
        filename=f"{complaint_id}_report.pdf",
        media_type="application/pdf"
    )

@app.get("/api/complaints")
async def get_all_complaints(status: Optional[str] = None, limit: int = 100):
    """Get all complaints with optional status filter"""
    complaints = load_complaints()
    
    # Filter by status if provided
    if status:
        complaints = [c for c in complaints if c.get('status') == status]
    
    # Sort by timestamp (newest first)
    complaints.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    
    # Limit results
    complaints = complaints[:limit]
    
    return {
        "complaints": complaints,
        "total": len(complaints),
        "filtered": status is not None
    }

@app.get("/api/stats")
async def get_complaint_stats():
    """Get complaint statistics"""
    complaints = load_complaints()
    
    if not complaints:
        return {"message": "No complaints found"}
    
    # Calculate statistics
    total_complaints = len(complaints)
    pending_complaints = len([c for c in complaints if c.get('status') == 'Pending'])
    completed_complaints = len([c for c in complaints if c.get('status') == 'Completed'])
    
    # Category distribution
    category_counts = {}
    for complaint in complaints:
        category = complaint.get('category', 'Unknown')
        category_counts[category] = category_counts.get(category, 0) + 1
    
    # Department distribution
    department_counts = {}
    for complaint in complaints:
        dept = complaint.get('department', 'Unknown')
        department_counts[dept] = department_counts.get(dept, 0) + 1
    
    return {
        "total_complaints": total_complaints,
        "pending_complaints": pending_complaints,
        "completed_complaints": completed_complaints,
        "completion_rate": (completed_complaints / total_complaints * 100) if total_complaints > 0 else 0,
        "category_distribution": category_counts,
        "department_distribution": department_counts
    }

def generate_pdf_report(complaint_record):
    """Generate PDF report for a complaint"""
    try:
        reports_dir = os.path.join(backend_dir, "reports")
        reports_dir = Path(reports_dir)
        reports_dir.mkdir(exist_ok=True)
        
        pdf_path = reports_dir / f"{complaint_record['complaint_id']}_report.pdf"
        print(f"Generating PDF at: {pdf_path}")
        
        pdf_generator.generate_complaint_report(complaint_record, str(pdf_path))
        
        print(f"PDF report generated: {pdf_path}")
        
    except Exception as e:
        print(f"Error generating PDF: {e}")

# Background task to clean up old files
@app.on_event("startup")
async def startup_event():
    """Initialize the application"""
    print("Starting Multimodal Civic Complaint API...")
    print("Model status:", "Loaded" if model_trainer.multimodal_classifier else "Not loaded")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
