from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any, Dict


@dataclass
class HistoryEntry:
    task_text: str
    category: str
    generated_at: str

    @classmethod
    def create(cls, task_text: str, category: str) -> "HistoryEntry":
        return cls(
            task_text=task_text,
            category=category,
            generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "HistoryEntry":
        return cls(
            task_text=str(data.get("task_text", "")),
            category=str(data.get("category", "")),
            generated_at=str(data.get("generated_at", "")),
        )
