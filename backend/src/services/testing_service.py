import asyncio, tempfile, subprocess, sys, os
from src.core.db import get_pool
from src.core.threadpool import executor

async def list_accessible_projects(current_user: dict):
    if current_user.get("role") == "admin":
        q, args = "SELECT id, name, base_url, description FROM api_projects ORDER BY id DESC", ()
    else:
        q, args = ("SELECT DISTINCT p.id,p.name,p.base_url,p.description FROM api_projects p JOIN project_groups pg ON p.id=pg.project_id JOIN user_groups ug ON pg.group_id=ug.group_id WHERE ug.user_id=%s ORDER BY p.id DESC", (current_user["uid"],))
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(q, args)
            rows = await cur.fetchall()
    return [{"id": r[0], "name": r[1], "base_url": r[2], "description": r[3]} for r in rows]

async def create_project(name, base_url, description, group_ids, created_by):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("INSERT INTO api_projects(name, base_url, description, created_by) VALUES(%s,%s,%s,%s)", (name, base_url, description, created_by))
            pid = cur.lastrowid
            for gid in group_ids:
                await cur.execute("INSERT IGNORE INTO project_groups(project_id,group_id) VALUES(%s,%s)", (pid, gid))
    return pid

async def list_cases_for_user(current_user: dict):
    if current_user.get("role") == "admin":
        q, args = ("SELECT tc.id,tc.project_id,p.name,tc.name,tc.method,tc.path,tc.expected_status FROM test_cases tc JOIN api_projects p ON tc.project_id=p.id ORDER BY tc.id DESC", ())
    else:
        q, args = ("SELECT DISTINCT tc.id,tc.project_id,p.name,tc.name,tc.method,tc.path,tc.expected_status FROM test_cases tc JOIN api_projects p ON tc.project_id=p.id JOIN test_case_groups tcg ON tc.id=tcg.case_id JOIN user_groups ug ON tcg.group_id=ug.group_id WHERE ug.user_id=%s ORDER BY tc.id DESC", (current_user["uid"],))
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(q, args)
            rows = await cur.fetchall()
    return [{"id": r[0], "project_id": r[1], "project_name": r[2], "name": r[3], "method": r[4], "path": r[5], "expected_status": r[6]} for r in rows]

async def create_case(project_id, name, method, path, headers_json, body_json, expected_status, group_ids, created_by):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("INSERT INTO test_cases(project_id,name,method,path,headers_json,body_json,expected_status,created_by) VALUES(%s,%s,%s,%s,%s,%s,%s,%s)", (project_id, name, method.upper(), path, headers_json, body_json, expected_status, created_by))
            cid = cur.lastrowid
            for gid in group_ids:
                await cur.execute("INSERT IGNORE INTO test_case_groups(case_id,group_id) VALUES(%s,%s)", (cid, gid))
    return cid

def _run_script_sync(script: str):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(script); temp = f.name
    try:
        p = subprocess.run([sys.executable, temp], capture_output=True, text=True, timeout=8)
        return {"returncode": p.returncode, "stdout": p.stdout[-4000:], "stderr": p.stderr[-4000:]}
    finally:
        try: os.remove(temp)
        except OSError: pass

async def execute_python_script(script: str):
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(executor, _run_script_sync, script)
