from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends
from src.api.deps import require_permission
from src.services.auth_service import (
    list_users_with_groups, list_groups, list_permissions,
    create_user, create_group, assign_user_groups, assign_group_permissions
)

router = APIRouter()

class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=6, max_length=128)
    role: str = "user"
    group_ids: list[int] = Field(default_factory=list)

class GroupCreate(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    description: str = ""

class UserGroupUpdate(BaseModel):
    user_id: int
    group_ids: list[int] = Field(default_factory=list)

class GroupPermissionUpdate(BaseModel):
    group_id: int
    permission_ids: list[int] = Field(default_factory=list)

@router.get("/users")
async def users(current_user=Depends(require_permission("admin.users.view"))):
    return {"users": await list_users_with_groups()}

@router.post("/users")
async def add_user(payload: UserCreate, current_user=Depends(require_permission("admin.users.manage"))):
    uid = await create_user(payload.username, payload.password, payload.role, payload.group_ids)
    return {"message": "created", "user_id": uid}

@router.get("/groups")
async def groups(current_user=Depends(require_permission("admin.groups.view"))):
    return {"groups": await list_groups()}

@router.post("/groups")
async def add_group(payload: GroupCreate, current_user=Depends(require_permission("admin.groups.manage"))):
    gid = await create_group(payload.name, payload.description)
    return {"message": "created", "group_id": gid}

@router.post("/users/groups")
async def update_user_groups(payload: UserGroupUpdate, current_user=Depends(require_permission("admin.users.manage"))):
    await assign_user_groups(payload.user_id, payload.group_ids)
    return {"message": "updated"}

@router.get("/permissions")
async def permissions(current_user=Depends(require_permission("admin.permissions.view"))):
    return {"permissions": await list_permissions()}

@router.post("/groups/permissions")
async def update_group_permissions(payload: GroupPermissionUpdate, current_user=Depends(require_permission("admin.permissions.manage"))):
    await assign_group_permissions(payload.group_id, payload.permission_ids)
    return {"message": "updated"}
