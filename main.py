"""FastAPI application for certification lifecycle handling."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict
import uuid

app = FastAPI(title="Autonomous Certification API")

# In-memory storage
certifications: Dict[str, dict] = {}


class CertificationCreate(BaseModel):
    name: str
    description: Optional[str] = None
    status: str = "pending"


class Certification(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    status: str


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/certifications", response_model=Certification)
def create_certification(cert: CertificationCreate):
    """Create a new certification."""
    cert_id = str(uuid.uuid4())[:8]
    certification = {
        "id": cert_id,
        "name": cert.name,
        "description": cert.description,
        "status": cert.status,
    }
    certifications[cert_id] = certification
    return certification


@app.get("/certifications/{cert_id}", response_model=Certification)
def get_certification(cert_id: str):
    """Get a certification by ID."""
    if cert_id not in certifications:
        raise HTTPException(status_code=404, detail="Certification not found")
    return certifications[cert_id]