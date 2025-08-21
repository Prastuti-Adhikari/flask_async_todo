import aiosqlite
from typing import List, Optional
from datetime import date, datetime
from .models import Task

CREATE_SQL = "
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT, -- ISO date YYYY-MM-DD
    completed INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT
);
"

class TaskRepository:
    def __init__(self, db_path: str = "todo.db") -> None:
        self.db_path = db_path

    async def init(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(CREATE_SQL)
            await db.commit()

    async def list_tasks(self) -> list[Task]:
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT id, title, description, due_date, completed FROM tasks ORDER BY completed ASC, id DESC") as cursor:
                rows = await cursor.fetchall()
                tasks: list[Task] = []
                for r in rows:
                    due = None
                    if r["due_date"]:
                        try:
                            due = date.fromisoformat(r["due_date"])  # type: ignore
                        except Exception:
                            due = None
                    tasks.append(Task(
                        id=r["id"],
                        title=r["title"],
                        description=r["description"],
                        due_date=due,
                        completed=bool(r["completed"]),
                    ))
                return tasks

    async def get_task(self, task_id: int) -> Optional[Task]:
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT id, title, description, due_date, completed FROM tasks WHERE id=?", (task_id,)) as cursor:
                r = await cursor.fetchone()
                if not r:
                    return None
                due = None
                if r["due_date"]:
                    try:
                        due = date.fromisoformat(r["due_date"])  # type: ignore
                    except Exception:
                        due = None
                return Task(
                    id=r["id"],
                    title=r["title"],
                    description=r["description"],
                    due_date=due,
                    completed=bool(r["completed"]),
                )

    async def add_task(self, task: Task) -> int:
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            cur = await db.execute(
                "INSERT INTO tasks (title, description, due_date, completed, updated_at) VALUES (?, ?, ?, ?, ?) ",
                (
                    task.title,
                    task.description,
                    task.due_date.isoformat() if task.due_date else None,
                    1 if task.completed else 0,
                    datetime.utcnow().isoformat(timespec="seconds"),
                ),
            )
            await db.commit()
            return cur.lastrowid

    async def update_task(self, task: Task) -> bool:
        assert task.id is not None, "Task.id required for update"
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            cur = await db.execute(
                "UPDATE tasks SET title=?, description=?, due_date=?, completed=?, updated_at=? WHERE id=?",
                (
                    task.title,
                    task.description,
                    task.due_date.isoformat() if task.due_date else None,
                    1 if task.completed else 0,
                    datetime.utcnow().isoformat(timespec="seconds"),
                    task.id,
                ),
            )
            await db.commit()
            return cur.rowcount > 0

    async def toggle_complete(self, task_id: int) -> bool:
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            # Flip the bit
            await db.execute("UPDATE tasks SET completed = 1 - completed, updated_at=? WHERE id=?", (datetime.utcnow().isoformat(timespec="seconds"), task_id))
            await db.commit()
            return True

    async def delete_task(self, task_id: int) -> bool:
        await self.init()
        async with aiosqlite.connect(self.db_path) as db:
            cur = await db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
            await db.commit()
            return cur.rowcount > 0