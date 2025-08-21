# Flask AsyncIO ToDo App

A fully functional ToDo web application using **Flask 3 (async routes)**, **aiosqlite**, and **OOP design** (entity, repository, and service layers).

## Features
- Add, list, edit, toggle complete, and delete tasks
- Async Flask routes powered by `async def` and `await`
- SQLite database via `aiosqlite` (no external DB needed)
- Simple, clean Bootstrap UI
- OOP Architecture:
  - `Task` (entity / dataclass)
  - `TaskRepository` (data persistence, async)
  - `TaskService` (business logic, async)
- Zero-config first run (DB auto-creates)

## Project Structure
```text
flask_async_todo/
├── app/
│   ├── app.py                # Flask app + routes (async)
│   ├── models.py             # Task entity (dataclass)
│   ├── repository.py         # TaskRepository (async, aiosqlite)
│   ├── service.py            # TaskService (async)
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   └── edit.html
│   └── static/
│       └── style.css
├── tests/
│   └── test_smoke.py         # Minimal smoke test
├── requirements.txt
└── README.md
```

## Quick Start (Dev)

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   python app/app.py
   ```

   The app starts on http://127.0.0.1:5000

3. Open in your browser and add your first task!

## Notes on Async + Flask
- Flask 3 supports `async def` route handlers. We're using `aiosqlite` for truly async DB I/O.
- When you run `python app/app.py`, we perform an async DB init (`init_db()`) once.
- You can safely use the built-in development server. For production, use an ASGI server like `hypercorn` or `uvicorn` via `asgi_app = app` (Flask provides ASGI compatibility).

## Running Tests
```bash
pip install pytest
pytest
```

## License
MIT