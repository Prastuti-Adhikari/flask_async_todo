import asyncio
from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path

from .repository import TaskRepository
from .service import TaskService, ValidationError

app = Flask(__name__)
app.secret_key = "dev-secret-change-me"

DB_PATH = str(Path(__file__).resolve().parent / "todo.db")
repo = TaskRepository(DB_PATH)
service = TaskService(repo)

async def init_db():
    await repo.init()

@app.get("/")
async def index():
    tasks = await service.list_tasks()
    return render_template("index.html", tasks=tasks)

@app.post("/tasks")
async def create_task():
    try:
        await service.create_task(
            title=request.form.get("title", ""),
            description=request.form.get("description"),
            due_date_str=request.form.get("due_date"),
        )
        flash("Task created!", "success")
    except ValidationError as ve:
        flash(str(ve), "danger")
    except Exception as e:
        flash(f"Unexpected error: {e}", "danger")
    return redirect(url_for("index"))

@app.get("/tasks/<int:task_id>/edit")
async def edit_task(task_id: int):
    task = await service.get_task(task_id)
    if not task:
        flash("Task not found", "warning")
        return redirect(url_for("index"))
    return render_template("edit.html", task=task)

@app.post("/tasks/<int:task_id>/edit")
async def update_task(task_id: int):
    completed = request.form.get("completed") == "on"
    try:
        ok = await service.update_task(
            task_id=task_id,
            title=request.form.get("title", ""),
            description=request.form.get("description"),
            due_date_str=request.form.get("due_date"),
            completed=completed,
        )
        if ok:
            flash("Task updated", "success")
        else:
            flash("Nothing updated", "warning")
    except ValidationError as ve:
        flash(str(ve), "danger")
    except Exception as e:
        flash(f"Unexpected error: {e}", "danger")
    return redirect(url_for("index"))

@app.post("/tasks/<int:task_id>/toggle")
async def toggle_task(task_id: int):
    await service.toggle_complete(task_id)
    return redirect(url_for("index"))

@app.post("/tasks/<int:task_id>/delete")
async def delete_task(task_id: int):
    await service.delete_task(task_id)
    flash("Task deleted", "info")
    return redirect(url_for("index"))

if __name__ == "__main__":
    asyncio.run(init_db())
    app.run(debug=True)