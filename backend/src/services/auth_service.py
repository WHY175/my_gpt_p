import bcrypt
from src.core.db import get_pool, hash_password

async def authenticate_user(username: str, password: str):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, username, password_hash, role FROM users WHERE username=%s LIMIT 1", (username,))
            row = await cur.fetchone()
    if not row:
        return None
    uid, uname, password_hash, role = row
    if not bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8")):
        return None
    return {"id": uid, "username": uname, "role": role}

async def get_user_groups_and_permissions(user_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT g.name FROM user_groups ug JOIN groups_def g ON ug.group_id=g.id WHERE ug.user_id=%s", (user_id,))
            groups = [r[0] for r in await cur.fetchall()]
            await cur.execute("SELECT DISTINCT p.code FROM user_groups ug JOIN group_permissions gp ON ug.group_id=gp.group_id JOIN permissions p ON gp.permission_id=p.id WHERE ug.user_id=%s", (user_id,))
            perms = [r[0] for r in await cur.fetchall()]
    return groups, perms

async def list_users_with_groups():
    pool = await get_pool()
    result = []
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, username, role FROM users ORDER BY id")
            users = await cur.fetchall()
            for uid, username, role in users:
                await cur.execute("SELECT g.name FROM user_groups ug JOIN groups_def g ON ug.group_id=g.id WHERE ug.user_id=%s", (uid,))
                groups = [r[0] for r in await cur.fetchall()]
                result.append({"id": uid, "username": username, "role": role, "groups": groups})
    return result

async def list_groups():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, name, description FROM groups_def ORDER BY id")
            rows = await cur.fetchall()
    return [{"id": r[0], "name": r[1], "description": r[2]} for r in rows]

async def list_permissions():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id, code, description FROM permissions ORDER BY id")
            rows = await cur.fetchall()
    return [{"id": r[0], "code": r[1], "description": r[2]} for r in rows]

async def create_user(username: str, password: str, role: str, group_ids: list[int]):
    pool = await get_pool()
    pwd_hash = hash_password(password)
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("INSERT INTO users(username, password_hash, role) VALUES(%s,%s,%s)", (username, pwd_hash, role))
            uid = cur.lastrowid
            for gid in group_ids:
                await cur.execute("INSERT IGNORE INTO user_groups(user_id, group_id) VALUES(%s,%s)", (uid, gid))
    return uid

async def create_group(name: str, description: str):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("INSERT INTO groups_def(name, description) VALUES(%s,%s)", (name, description))
            gid = cur.lastrowid
    return gid

async def assign_user_groups(user_id: int, group_ids: list[int]):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("DELETE FROM user_groups WHERE user_id=%s", (user_id,))
            for gid in group_ids:
                await cur.execute("INSERT IGNORE INTO user_groups(user_id, group_id) VALUES(%s,%s)", (user_id, gid))

async def assign_group_permissions(group_id: int, permission_ids: list[int]):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("DELETE FROM group_permissions WHERE group_id=%s", (group_id,))
            for pid in permission_ids:
                await cur.execute("INSERT IGNORE INTO group_permissions(group_id, permission_id) VALUES(%s,%s)", (group_id, pid))
