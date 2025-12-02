from fastapi import FastAPI
from app.database import engine
from app import models
from app.api.endpoints import students, groups

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student API",
    description="API for managing students and groups",
    version="1.0.0"
)

# Include routers
app.include_router(students.router, prefix="/api/students", tags=["students"])
app.include_router(groups.router, prefix="/api/groups", tags=["groups"])

@app.get("/")
def read_root():
    return {"message": "Student API is running"}