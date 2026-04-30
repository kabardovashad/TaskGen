from models import HistoryEntry
from services.task_service import TaskService


class FakeStorage:
    def __init__(self) -> None:
        self.saved_history = []

    def load_history(self):
        return []

    def save_history(self, history):
        self.saved_history = list(history)


def test_generate_task_uses_random_choice_and_saves_history():
    storage = FakeStorage()

    def pick_last(tasks):
        return tasks[-1]

    service = TaskService(storage_service=storage, random_choice=pick_last)
    entry = service.generate_task()

    assert isinstance(entry, HistoryEntry)
    assert entry.task_text == service.tasks[-1].text
    assert entry.category == service.tasks[-1].category
    assert len(service.history) == 1
    assert len(storage.saved_history) == 1


def test_filter_history_by_category():
    storage = FakeStorage()
    service = TaskService(storage_service=storage)
    service.history = [
        HistoryEntry(task_text="A", category="Учёба", generated_at="2026-01-01 10:00:00"),
        HistoryEntry(task_text="B", category="Спорт", generated_at="2026-01-01 11:00:00"),
        HistoryEntry(task_text="C", category="Учёба", generated_at="2026-01-01 12:00:00"),
    ]

    all_items = service.filter_history("Все категории")
    study_items = service.filter_history("Учёба")

    assert len(all_items) == 3
    assert len(study_items) == 2
    assert all(item.category == "Учёба" for item in study_items)


def test_add_custom_task_validation():
    storage = FakeStorage()
    service = TaskService(storage_service=storage)

    try:
        service.add_custom_task("   ", "Учёба")
        assert False, "Ожидалось исключение ValueError"
    except ValueError as error:
        assert str(error) == "Задача не может быть пустой"
