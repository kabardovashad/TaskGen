import json

from models import HistoryEntry
from services.storage_service import StorageService


def test_save_and_load_history(tmp_path):
    file_path = tmp_path / "data.json"
    storage = StorageService(str(file_path))
    history = [
        HistoryEntry(task_text="Прочитать статью", category="Учёба", generated_at="2026-01-01 10:00:00"),
        HistoryEntry(task_text="Погулять", category="Отдых", generated_at="2026-01-01 11:00:00"),
    ]

    storage.save_history(history)
    loaded = storage.load_history()

    assert len(loaded) == 2
    assert loaded[0].task_text == "Прочитать статью"
    assert loaded[1].category == "Отдых"


def test_load_missing_file_returns_empty_list(tmp_path):
    file_path = tmp_path / "missing.json"
    storage = StorageService(str(file_path))

    loaded = storage.load_history()

    assert loaded == []


def test_load_corrupted_json_returns_empty_list(tmp_path):
    file_path = tmp_path / "bad.json"
    file_path.write_text("{not_valid_json}", encoding="utf-8")
    storage = StorageService(str(file_path))

    loaded = storage.load_history()

    assert loaded == []


def test_saved_file_is_json_list(tmp_path):
    file_path = tmp_path / "data.json"
    storage = StorageService(str(file_path))
    history = [HistoryEntry(task_text="Сделать зарядку", category="Спорт", generated_at="2026-01-01 09:00:00")]

    storage.save_history(history)
    raw = file_path.read_text(encoding="utf-8")
    parsed = json.loads(raw)

    assert isinstance(parsed, list)
    assert parsed[0]["task_text"] == "Сделать зарядку"
