from fastapi import FastAPI, APIRouter, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import shutil

from models import ContactMessage, ContactMessageCreate, ContactMessageResponse
from utils import get_resume_path, resume_exists, get_resume_last_modified


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

# Contact Form Endpoint
@api_router.post("/contact", response_model=ContactMessageResponse)
async def submit_contact(contact: ContactMessageCreate):
    """Handle contact form submissions"""
    try:
        # Create contact message object
        contact_msg = ContactMessage(**contact.model_dump())
        
        # Convert to dict and serialize datetime for MongoDB
        doc = contact_msg.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        
        # Save to database
        result = await db.contact_messages.insert_one(doc)
        
        logger.info(f"Contact message received from {contact.email}")
        
        return ContactMessageResponse(
            success=True,
            message="Thank you for reaching out! I'll get back to you soon.",
            id=contact_msg.id
        )
    except Exception as e:
        logger.error(f"Error saving contact message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to send message")

# Get all contact messages (optional - for admin)
@api_router.get("/contact/messages")
async def get_contact_messages():
    """Get all contact messages"""
    try:
        messages = await db.contact_messages.find({}, {"_id": 0}).sort("created_at", -1).to_list(100)
        
        # Convert ISO string timestamps back to datetime objects
        for msg in messages:
            if isinstance(msg['created_at'], str):
                msg['created_at'] = datetime.fromisoformat(msg['created_at'])
        
        return messages
    except Exception as e:
        logger.error(f"Error fetching contact messages: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch messages")

# Resume Upload Endpoint
@api_router.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    """Upload resume PDF file"""
    try:
        # Check file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Save file
        resume_path = get_resume_path()
        with open(resume_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"Resume uploaded successfully: {file.filename}")
        
        return {
            "success": True,
            "message": "Resume uploaded successfully",
            "filename": file.filename
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Error uploading resume: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to upload resume")

# Resume Download Endpoint
@api_router.get("/resume/download")
async def download_resume():
    """Download resume PDF file"""
    try:
        resume_path = get_resume_path()
        
        if not resume_exists():
            raise HTTPException(status_code=404, detail="Resume not found")
        
        return FileResponse(
            path=resume_path,
            media_type="application/pdf",
            filename="Janki_Sharan_Resume.pdf",
            headers={"Content-Disposition": "attachment; filename=Janki_Sharan_Resume.pdf"}
        )
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Error downloading resume: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to download resume")

# Resume Status Endpoint
@api_router.get("/resume/status")
async def resume_status():
    """Check if resume exists and get last modified time"""
    try:
        exists = resume_exists()
        last_modified = get_resume_last_modified()
        
        return {
            "exists": exists,
            "last_modified": datetime.fromtimestamp(last_modified).isoformat() if last_modified else None
        }
    except Exception as e:
        logger.error(f"Error checking resume status: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to check resume status")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()