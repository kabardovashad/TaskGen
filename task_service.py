import random
from typing import Callable, List, Optional

from models import HistoryEntry, Task
from services.storage_service import StorageService


class TaskService:
    CATEGORIES = ["Учёба", "Спорт", "Работа", "Отдых"]

    def __init__(
        self,
        storage_service: StorageService,
        random_choice: Optional[Callable[[List[Task]], Task]] = None,
    ) -> None:
        self.storage_service = storage_service
        self.random_choice = random_choice or random.choice
        self.tasks: List[Task] = [
            Task("Прочитать статью", "Учёба"),
            Task("Сделать зарядку", "Спорт"),
            Task("Погулять", "Отдых"),
            Task("Сделать домашнее задание", "Учёба"),
            Task("Подготовить отчёт", "Работа"),
            Task("Сделать перерыв на 10 минут", "Отдых"),
        ]
        self.history: List[HistoryEntry] = self.storage_service.load_history()

    def generate_task(self) -> HistoryEntry:
        selected_task = self.random_choice(self.tasks)
        entry = HistoryEntry.create(
            task_text=selected_task.text,
            category=selected_task.category,
        )
        self.history.append(entry)
        self.storage_service.save_history(self.history)
        return entry

    def add_custom_task(self, task_text: str, category: str) -> None:
        clean_text = task_text.strip()
        if not clean_text:
            raise ValueError("Задача не может быть пустой")
        if category not in self.CATEGORIES:
            raise ValueError("Некорректная категория")
        self.tasks.append(Task(clean_text, category))

    def filter_history(self, category: str) -> List[HistoryEntry]:
        if category == "Все категории":
            return list(self.history)
        return [entry for entry in self.history if entry.category == category]

    def clear_history(self) -> None:
        self.history.clear()
        self.storage_service.save_history(self.history)
