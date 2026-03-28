from pathlib import Path
import aiomysql
import bcrypt
from src.core.config import settings

_pool = None

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

async def init_db():
    global _pool
    if _pool is None:
        _pool = await aiomysql.create_pool(
            host=settings.MYSQL_HOST,
            port=settings.MYSQL_PORT,
            user=settings.MYSQL_USER,
            password=settings.MYSQL_PASSWORD,
            db=settings.MYSQL_DB,
            minsize=1,
            maxsize=10,
            autocommit=True,
            charset="utf8mb4",
        )
    await run_migrations()
    await seed_default_data()

async def get_pool():
    if _pool is None:
        await init_db()
    return _pool

async def close_db():
    global _pool
    if _pool is not None:
        _pool.close()
        await _pool.wait_closed()
        _pool = None

async def run_migrations():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                '''
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version VARCHAR(255) PRIMARY KEY,
                    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                '''
            )

            migrations_dir = Path("/srv/backend/migrations")
            if not migrations_dir.exists():
                return

            migration_files = sorted(
                [p for p in migrations_dir.iterdir() if p.is_file() and p.suffix.lower() == ".sql"],
                key=lambda p: p.name
            )

            for migration_file in migration_files:
                version = migration_file.name
                await cur.execute("SELECT version FROM schema_migrations WHERE version=%s LIMIT 1", (version,))
                if await cur.fetchone():
                    continue

                sql_content = migration_file.read_text(encoding="utf-8")
                for statement in split_sql_statements(sql_content):
                    stmt = statement.strip()
                    if stmt:
                        await cur.execute(stmt)

                await cur.execute("INSERT INTO schema_migrations(version) VALUES(%s)", (version,))

async def seed_default_data():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            users = [
                (1, "admin", "admin123", "admin"),
                (2, "alice", "alice123", "user"),
                (3, "bob", "bob123", "user"),
                (4, "carol", "carol123", "user"),
            ]
            for uid, username, plain_password, role in users:
                await cur.execute("SELECT id FROM users WHERE id=%s OR username=%s LIMIT 1", (uid, username))
                if not await cur.fetchone():
                    await cur.execute(
                        "INSERT INTO users(id, username, password_hash, role) VALUES(%s,%s,%s,%s)",
                        (uid, username, hash_password(plain_password), role),
                    )

            await cur.execute("SELECT id, name FROM groups_def")
            group_map = {name: gid for gid, name in await cur.fetchall()}

            for user_id, group_name in [(2, "backend"), (2, "qa"), (3, "qa"), (4, "ops")]:
                gid = group_map.get(group_name)
                if gid:
                    await cur.execute(
                        "INSERT IGNORE INTO user_groups(user_id, group_id) VALUES(%s,%s)",
                        (user_id, gid)
                    )

            await cur.execute("SELECT id, code FROM permissions")
            perm_map = {code: pid for pid, code in await cur.fetchall()}

            grants = {
                "backend": [
                    "testing.projects.view", "testing.projects.manage",
                    "testing.cases.view", "testing.cases.manage",
                    "testing.script.run"
                ],
                "qa": [
                    "testing.projects.view", "testing.cases.view",
                    "testing.cases.manage", "testing.script.run"
                ],
                "ops": [
                    "testing.projects.view", "testing.cases.view"
                ],
            }

            for group_name, codes in grants.items():
                gid = group_map.get(group_name)
                if not gid:
                    continue
                for code in codes:
                    pid = perm_map.get(code)
                    if pid:
                        await cur.execute(
                            "INSERT IGNORE INTO group_permissions(group_id, permission_id) VALUES(%s,%s)",
                            (gid, pid)
                        )

def split_sql_statements(sql_content: str):
    statements = []
    current = []
    in_single = False
    in_double = False
    prev = ""

    for ch in sql_content:
        if ch == "'" and not in_double and prev != "\\": 
            in_single = not in_single
        elif ch == '"' and not in_single and prev != "\\": 
            in_double = not in_double

        if ch == ";" and not in_single and not in_double:
            statements.append("".join(current))
            current = []
        else:
            current.append(ch)
        prev = ch

    tail = "".join(current).strip()
    if tail:
        statements.append(tail)
    return statements
