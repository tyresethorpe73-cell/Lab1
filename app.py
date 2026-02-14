from pydantic import BaseModel,Field
from uuid import UUID, uuid4
from datetime import datetime

from fastapi import FastAPI,status,HTTPException
app = FastAPI()

class Project(BaseModel):
    id: UUID = Field(default_factory =uuid4)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    title: str
    description: str
    engineer: str
    status: str

projects = [

]
@app.get("/")
def home():
    return {"Random message": "API is running"} 

# Post endpoint 
@app.post("/projects", status_code=status.HTTP_201_CREATED)
def create_project(Project: Project):
    projects.append(Project)
    return Project

# Get request for all projects
# This is just to fetch all the projects that we have one server is running
@app.get("/projects")
def fetch_all_projects():
    return projects

# Get Project by ID
@app.get("/projects/{project_id}")
def get_project_by_id(project_id: UUID):

    for project in projects:
        if project.id == project_id:
            return project

    raise HTTPException(
        status_code=404,
        detail="Project not found"
    )

# Filtering the data using the datetime module
@app.get("/projects/filter/bydate")
def fetch_projects_bydate(start: datetime, end: datetime):

    if start > end:
        raise HTTPException(
            status_code=400,
            detail="Start date must be before end date"
        )

    filtered = []

    for project in projects:
        if start <= project.created_at <= end:
            filtered.append(project)

    return filtered

