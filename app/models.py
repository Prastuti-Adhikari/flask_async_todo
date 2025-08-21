from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass
class Task:
    id: Optional[int]
    title: str
    description: Optional[str] = None
    due_date: Optional[date] = None
    completed: bool = False