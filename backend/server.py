from fastapi import FastAPI, APIRouter, UploadFile, File, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import base64
import json
import asyncio
from io import BytesIO

# Lithuania timezone
LITHUANIA_TZ = ZoneInfo("Europe/Vilnius")

ROOT_DIR = Path(__file__).parent
DATA_DIR = ROOT_DIR / 'data'
PHOTOS_DIR = DATA_DIR / 'photos'

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
PHOTOS_DIR.mkdir(exist_ok=True)

load_dotenv(ROOT_DIR / '.env')

# JSON file paths
SESSIONS_FILE = DATA_DIR / 'sessions.json'
SCHEDULES_FILE = DATA_DIR / 'schedules.json'
SETTINGS_FILE = DATA_DIR / 'settings.json'

# Initialize files if they don't exist
for file_path in [SESSIONS_FILE, SCHEDULES_FILE]:
    if not file_path.exists():
        file_path.write_text('[]')
if not SETTINGS_FILE.exists():
    SETTINGS_FILE.write_text('{}')

# Create the main app
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Helper functions for JSON storage
def read_json(file_path):
    """Read JSON file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Error reading {file_path}: {e}")
        return [] if file_path != SETTINGS_FILE else {}

def write_json(file_path, data):
    """Write JSON file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
        return True
    except Exception as e:
        logger.error(f"Error writing {file_path}: {e}")
        return False

# Models
class WorkSchedule(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    month: str  # YYYY-MM format
    work_days: List[dict]  # List of {date: "YYYY-MM-DD", start: "HH:MM", end: "HH:MM"}
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(LITHUANIA_TZ))

class AppSettings(BaseModel):
    recipient_email: str = "povilas999999999@yahoo.com"
    email_subject: str = "Prašau apmokėti už viršvalandžius"
    email_body_template: str = """Sveiki,

Prašau apmokėti už viršvalandžius.

Data: {date}
Darbo pradžia: {start_time}
Darbo pabaiga: {end_time}
Viršvalandžiai: {overtime_hours} val. ({overtime_minutes} min.)
{photo_line}
Pagarbiai"""
    geofence_radius: int = 100
    overtime_threshold_minutes: int = 5
    end_of_day_reminder_minutes: int = 15
    auto_send_email_on_geofence: bool = False
    work_location: Optional[dict] = None
    updated_at: datetime = Field(default_factory=lambda: datetime.now(LITHUANIA_TZ))

class WorkSession(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    date: str
    start_time: datetime
    end_time: Optional[datetime] = None
    latitude: float
    longitude: float
    scheduled_start: Optional[str] = None
    scheduled_end: Optional[str] = None
    overtime_minutes: int = 0
    photo_ids: List[str] = []  # List of photo filenames
    email_sent: bool = False

class WorkSessionStart(BaseModel):
    date: str
    latitude: float
    longitude: float

class WorkSessionEnd(BaseModel):
    session_id: str
    latitude: float
    longitude: float

class PhotoUpload(BaseModel):
    session_id: str
    photo_base64: str

class EmailSendRequest(BaseModel):
    session_id: str

class FileUploadRequest(BaseModel):
    file_content: str  # base64 encoded file
    file_name: str
    month: Optional[str] = None

class SettingsUpdate(BaseModel):
    recipient_email: Optional[str] = None
    email_subject: Optional[str] = None
    email_body_template: Optional[str] = None
    geofence_radius: Optional[int] = None
    overtime_threshold_minutes: Optional[int] = None
    end_of_day_reminder_minutes: Optional[int] = None
    auto_send_email_on_geofence: Optional[bool] = None
    work_location: Optional[dict] = None

# Email sending function
def send_email_with_photos(recipient: str, subject: str, body: str, photo_ids: List[str]):
    """Send email with photos attached"""
    try:
        sender_email = os.getenv('SENDER_EMAIL', 'pauliusbosas.nvc@gmail.com')
        sender_password = os.getenv('SENDER_PASSWORD', 'afsgfbwuirqgyafg')
        
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'html'))
        
        # Attach photos
        logger.info(f"Attempting to attach {len(photo_ids)} photos")
        for idx, photo_id in enumerate(photo_ids):
            try:
                photo_path = PHOTOS_DIR / photo_id
                if not photo_path.exists():
                    logger.warning(f"Photo {photo_id} not found")
                    continue
                
                with open(photo_path, 'rb') as f:
                    photo_data = f.read()
                
                logger.info(f"Photo {idx+1} loaded, size: {len(photo_data)} bytes")
                
                part = MIMEBase('image', 'jpeg')
                part.set_payload(photo_data)
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename=darbo_nuotrauka_{idx+1}.jpg')
                msg.attach(part)
                logger.info(f"Photo {idx+1} attached successfully")
            except Exception as e:
                logger.error(f"Error attaching photo {photo_id}: {str(e)}")
        
        # Connect to Gmail SMTP with SSL
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
        
        logger.info(f"Email sent successfully to {recipient}")
        return True
        
    except Exception as e:
        logger.error(f"Error sending email: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to send email: {str(e)}")

# Routes
@api_router.get("/")
async def root():
    return {"message": "Overtime Tracking API (JSON Storage)"}

@api_router.get("/health")
async def health_check():
    return {"status": "healthy", "storage": "json"}

# Schedule endpoints
@api_router.get("/schedule/current")
async def get_current_schedule():
    """Get the most recent schedule"""
    schedules = read_json(SCHEDULES_FILE)
    if not schedules:
        return {"schedule": None}
    
    # Sort by uploaded_at descending
    schedules.sort(key=lambda x: x.get('uploaded_at', ''), reverse=True)
    return {"schedule": schedules[0]}

@api_router.delete("/schedule/{schedule_id}")
async def delete_schedule(schedule_id: str):
    """Delete a schedule"""
    schedules = read_json(SCHEDULES_FILE)
    schedules = [s for s in schedules if s.get('id') != schedule_id]
    write_json(SCHEDULES_FILE, schedules)
    return {"success": True}

@api_router.post("/schedule/manual")
async def create_manual_schedule(data: dict):
    """Create a manual schedule"""
    try:
        work_days = data.get('work_days', [])
        
        if not work_days:
            raise HTTPException(status_code=400, detail="No work days provided")
        
        # Determine month from first work day
        if work_days:
            first_date = work_days[0].get('date', '')
            month = '-'.join(first_date.split('-')[:2]) if '-' in first_date else datetime.now(LITHUANIA_TZ).strftime('%Y-%m')
        else:
            month = datetime.now(LITHUANIA_TZ).strftime('%Y-%m')
        
        schedule = WorkSchedule(
            month=month,
            work_days=work_days,
            uploaded_at=datetime.now(LITHUANIA_TZ)
        )
        
        schedule_dict = schedule.dict()
        schedule_dict['pdf_filename'] = 'Rankinis įvedimas'  # Add filename for display
        
        schedules = read_json(SCHEDULES_FILE)
        schedules.append(schedule_dict)
        write_json(SCHEDULES_FILE, schedules)
        
        logger.info(f"Manual schedule created: {len(work_days)} work days")
        
        return {"success": True, "schedule": schedule.dict()}
    except Exception as e:
        logger.error(f"Error creating manual schedule: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Parse CSV/TXT schedule
def parse_schedule_text(text: str, month: str):
    """Parse schedule from CSV/TXT text"""
    work_days = []
    lines = text.strip().split('\n')
    
    for line in lines[1:]:  # Skip header
        parts = line.strip().split(',')
        if len(parts) < 3:
            continue
        
        try:
            day = parts[0].strip()
            start_time = parts[1].strip()
            end_time = parts[2].strip()
            
            # Skip if day is empty
            if not day:
                continue
            
            # Skip rest days (P, M, etc.)
            if not start_time or start_time in ['P', 'M', 'p', 'm'] or not end_time or end_time in ['P', 'M', 'p', 'm']:
                logger.info(f"Skipping rest day: {day}")
                continue
            
            # Skip invalid times (00:00 end time usually means no work)
            if end_time == '00:00':
                logger.info(f"Skipping day {day} with 00:00 end time")
                continue
            
            # Construct full date
            year, month_num = month.split('-')
            date_str = f"{year}-{month_num}-{day.zfill(2)}"
            
            # Validate date
            try:
                datetime.strptime(date_str, '%Y-%m-%d')
            except ValueError:
                logger.warning(f"Day {day} invalid for {month}")
                continue
            
            work_days.append({
                "date": date_str,
                "start": start_time,
                "end": end_time
            })
            logger.info(f"Added work day: {date_str} {start_time}-{end_time}")
        except Exception as e:
            logger.error(f"Error parsing line '{line}': {e}")
            continue
    
    logger.info(f"Successfully parsed {len(work_days)} work days")
    return work_days

class FileUploadRequest(BaseModel):
    file_content: str  # base64 encoded file
    file_name: str
    month: Optional[str] = None

@api_router.post("/schedule/upload-file")
async def upload_schedule_file(request: FileUploadRequest):
    """Upload schedule CSV/TXT file (base64 encoded)"""
    try:
        # Decode base64
        if request.file_content.startswith('data:'):
            # Remove data URL prefix
            base64_data = request.file_content.split(',')[1]
        else:
            base64_data = request.file_content
        
        file_bytes = base64.b64decode(base64_data)
        text = file_bytes.decode('utf-8')
        
        month = request.month
        if not month:
            now = datetime.now(LITHUANIA_TZ)
            month = now.strftime('%Y-%m')
        
        work_days = parse_schedule_text(text, month)
        
        if not work_days:
            raise HTTPException(status_code=400, detail="No valid work days found")
        
        schedule = WorkSchedule(
            month=month,
            work_days=work_days
        )
        
        schedule_dict = schedule.dict()
        schedule_dict['pdf_filename'] = request.file_name  # Add filename for display
        
        schedules = read_json(SCHEDULES_FILE)
        schedules.append(schedule_dict)
        write_json(SCHEDULES_FILE, schedules)
        
        logger.info(f"Schedule uploaded: {len(work_days)} work days for {month}")
        
        return {"success": True, "schedule": schedule.dict(), "work_days_count": len(work_days)}
    except Exception as e:
        logger.error(f"Error uploading schedule: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Work session endpoints
@api_router.post("/session/start")
async def start_work_session(request: WorkSessionStart):
    """Start a new work session"""
    sessions = read_json(SESSIONS_FILE)
    
    # Get schedule for today
    schedules = read_json(SCHEDULES_FILE)
    scheduled_start = None
    scheduled_end = None
    
    if schedules:
        schedules.sort(key=lambda x: x.get('uploaded_at', ''), reverse=True)
        current_schedule = schedules[0]
        
        for day in current_schedule.get('work_days', []):
            if day['date'] == request.date:
                scheduled_start = day['start']
                scheduled_end = day['end']
                break
    
    session = WorkSession(
        date=request.date,
        start_time=datetime.now(LITHUANIA_TZ),
        latitude=request.latitude,
        longitude=request.longitude,
        scheduled_start=scheduled_start,
        scheduled_end=scheduled_end
    )
    
    sessions.append(session.dict())
    write_json(SESSIONS_FILE, sessions)
    
    logger.info(f"Started work session at GPS: {request.latitude}, {request.longitude}")
    
    return {"success": True, "session": session.dict()}

@api_router.post("/session/end")
async def end_work_session(request: WorkSessionEnd):
    """End a work session"""
    sessions = read_json(SESSIONS_FILE)
    
    session = next((s for s in sessions if s['id'] == request.session_id), None)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    end_time = datetime.now(LITHUANIA_TZ)
    session['end_time'] = end_time.isoformat()
    
    # Calculate overtime
    overtime_minutes = 0
    if session.get('scheduled_end'):
        try:
            scheduled_end_str = session['scheduled_end']
            hours, minutes = map(int, scheduled_end_str.split(':'))
            
            scheduled_end_dt = end_time.replace(hour=hours, minute=minutes, second=0, microsecond=0)
            
            if end_time > scheduled_end_dt:
                overtime_minutes = int((end_time - scheduled_end_dt).total_seconds() / 60)
            
            logger.info(f"Overtime calculation: end_time={end_time}, scheduled_end={scheduled_end_dt}, overtime_minutes={overtime_minutes}")
        except Exception as e:
            logger.error(f"Error calculating overtime: {e}")
    
    session['overtime_minutes'] = overtime_minutes
    
    # Update sessions
    sessions = [s if s['id'] != request.session_id else session for s in sessions]
    write_json(SESSIONS_FILE, sessions)
    
    logger.info(f"Ended work session at GPS: {request.latitude}, {request.longitude}, overtime: {overtime_minutes} min")
    
    # Auto-send email if configured
    settings = read_json(SETTINGS_FILE)
    if settings and overtime_minutes > 0:
        try:
            await send_overtime_email(EmailSendRequest(session_id=request.session_id))
        except Exception as e:
            logger.error(f"Auto-email failed: {e}")
    
    return {"success": True, "session": session, "overtime_minutes": overtime_minutes}

@api_router.post("/session/photo")
async def add_session_photo(request: PhotoUpload):
    """Add a photo to a work session"""
    sessions = read_json(SESSIONS_FILE)
    
    session = next((s for s in sessions if s['id'] == request.session_id), None)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Save photo as file
    photo_id = f"{request.session_id}_{len(session.get('photo_ids', []))}_{uuid.uuid4().hex[:8]}.jpg"
    photo_path = PHOTOS_DIR / photo_id
    
    try:
        # Decode base64
        photo_data = base64.b64decode(request.photo_base64)
        
        # Save to file
        with open(photo_path, 'wb') as f:
            f.write(photo_data)
        
        logger.info(f"Photo saved: {photo_id}, size: {len(photo_data)} bytes")
        
        # Add to session
        if 'photo_ids' not in session:
            session['photo_ids'] = []
        session['photo_ids'].append(photo_id)
        
        # Update sessions
        sessions = [s if s['id'] != request.session_id else session for s in sessions]
        write_json(SESSIONS_FILE, sessions)
        
        return {"success": True, "photo_count": len(session['photo_ids'])}
    except Exception as e:
        logger.error(f"Error saving photo: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save photo: {str(e)}")

@api_router.get("/session/active")
async def get_active_session():
    """Get the current active session"""
    sessions = read_json(SESSIONS_FILE)
    
    # Find session without end_time
    active = next((s for s in sessions if not s.get('end_time')), None)
    
    if not active:
        return {"session": None}
    
    return {"session": active}

@api_router.post("/email/send")
async def send_overtime_email(request: EmailSendRequest):
    """Send overtime email with photos"""
    sessions = read_json(SESSIONS_FILE)
    
    session = next((s for s in sessions if s['id'] == request.session_id), None)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    settings = read_json(SETTINGS_FILE)
    if not settings:
        settings = AppSettings().dict()
    
    recipient = settings.get('recipient_email', 'povilas999999999@yahoo.com')
    subject = settings.get('email_subject', 'Prašau apmokėti už viršvalandžius')
    email_template = settings.get('email_body_template', AppSettings().email_body_template)
    
    overtime_minutes = session.get('overtime_minutes', 0)
    overtime_hours = overtime_minutes / 60
    
    # Photo count and line
    photo_count = len(session.get('photo_ids', []))
    if photo_count > 0:
        photo_line = f"\nPridėtos {photo_count} darbo nuotraukos.\n"
    else:
        photo_line = ""
    
    scheduled_start = session.get('scheduled_start', 'N/A')
    scheduled_end = session.get('scheduled_end', 'N/A')
    
    # Get end time
    end_time_str = session.get('end_time', 'N/A')
    if end_time_str != 'N/A':
        try:
            end_time = datetime.fromisoformat(end_time_str)
            if end_time.tzinfo is None:
                end_time = end_time.replace(tzinfo=timezone.utc)
            end_time = end_time.astimezone(LITHUANIA_TZ)
            actual_end_str = end_time.strftime('%H:%M')
        except:
            actual_end_str = 'N/A'
    else:
        actual_end_str = 'N/A'
    
    # Format email body
    body_text = email_template.format(
        date=session['date'],
        start_time=scheduled_start,
        end_time=actual_end_str,
        overtime_hours=f"{overtime_hours:.2f}",
        overtime_minutes=overtime_minutes,
        photo_line=photo_line
    )
    
    body_html = f"""
    <html>
    <body>
        <pre style="font-family: Arial, sans-serif; font-size: 14px; line-height: 1.6;">
{body_text}
        </pre>
    </body>
    </html>
    """
    
    send_email_with_photos(recipient, subject, body_html, session.get('photo_ids', []))
    
    # Mark email as sent
    session['email_sent'] = True
    sessions = [s if s['id'] != request.session_id else session for s in sessions]
    write_json(SESSIONS_FILE, sessions)
    
    return {"success": True, "message": "Email sent successfully"}

@api_router.get("/sessions/history")
async def get_session_history(limit: int = 30):
    """Get work session history"""
    sessions = read_json(SESSIONS_FILE)
    
    # Sort by start_time descending
    sessions.sort(key=lambda x: x.get('start_time', ''), reverse=True)
    
    return {"sessions": sessions[:limit]}

# Settings endpoints
@api_router.get("/settings")
async def get_settings():
    """Get app settings"""
    settings = read_json(SETTINGS_FILE)
    if not settings:
        settings = AppSettings().dict()
    return {"settings": settings}

@api_router.post("/settings")
async def update_settings(settings_update: SettingsUpdate):
    """Update app settings"""
    settings = read_json(SETTINGS_FILE)
    if not settings:
        settings = AppSettings().dict()
    
    # Update only provided fields
    update_data = settings_update.dict(exclude_unset=True)
    settings.update(update_data)
    settings['updated_at'] = datetime.now(LITHUANIA_TZ).isoformat()
    
    write_json(SETTINGS_FILE, settings)
    
    return {"settings": settings}

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv('PORT', 8001))
    uvicorn.run(app, host="0.0.0.0", port=port, reload=True)
