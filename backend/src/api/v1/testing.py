from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends
from src.api.deps import require_permission
from src.services.testing_service import list_accessible_projects, create_project, list_cases_for_user, create_case, execute_python_script

router = APIRouter()

class ProjectCreate(BaseModel):
    name: str = Field(min_length=1, max_length=128)
    base_url: str = Field(min_length=1, max_length=512)
    description: str = Field(default="", max_length=255)
    group_ids: list[int] = Field(default_factory=list)

class CaseCreate(BaseModel):
    project_id: int
    name: str = Field(min_length=1, max_length=128)
    method: str = Field(default="GET", max_length=16)
    path: str = Field(min_length=1, max_length=255)
    headers_json: str = Field(default="{}")
    body_json: str = Field(default="{}")
    expected_status: int = 200
    group_ids: list[int] = Field(default_factory=list)

class ScriptRunRequest(BaseModel):
    script: str = Field(min_length=1, max_length=5000)

@router.get("/projects")
async def projects(current_user=Depends(require_permission("testing.projects.view"))):
    return {"projects": await list_accessible_projects(current_user)}

@router.post("/projects")
async def add_project(payload: ProjectCreate, current_user=Depends(require_permission("testing.projects.manage"))):
    pid = await create_project(payload.name, payload.base_url, payload.description, payload.group_ids, current_user["uid"])
    return {"message": "created", "project_id": pid}

@router.get("/cases")
async def cases(current_user=Depends(require_permission("testing.cases.view"))):
    return {"cases": await list_cases_for_user(current_user)}

@router.post("/cases")
async def add_case(payload: CaseCreate, current_user=Depends(require_permission("testing.cases.manage"))):
    cid = await create_case(payload.project_id, payload.name, payload.method, payload.path, payload.headers_json, payload.body_json, payload.expected_status, payload.group_ids, current_user["uid"])
    return {"message": "created", "case_id": cid}

@router.post("/script/run")
async def run_script(payload: ScriptRunRequest, current_user=Depends(require_permission("testing.script.run"))):
    return await execute_python_script(payload.script)
