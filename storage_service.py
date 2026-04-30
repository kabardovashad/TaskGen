import json
from pathlib import Path
from typing import List

from models import HistoryEntry


class StorageService:
    def __init__(self, file_path: str) -> None:
        self.file_path = Path(file_path)

    def load_history(self) -> List[HistoryEntry]:
        if not self.file_path.exists():
            return []

        try:
            raw_data = self.file_path.read_text(encoding="utf-8")
            parsed = json.loads(raw_data)
        except (OSError, json.JSONDecodeError):
            return []

        if not isinstance(parsed, list):
            return []

        return [HistoryEntry.from_dict(item) for item in parsed if isinstance(item, dict)]

    def save_history(self, history: List[HistoryEntry]) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        data = [entry.to_dict() for entry in history]
        self.file_path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
