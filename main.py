from services import StorageService, TaskService
from ui import TaskGeneratorApp


def main() -> None:
    storage_service = StorageService("data/data.json")
    task_service = TaskService(storage_service=storage_service)
    app = TaskGeneratorApp(task_service=task_service)
    app.mainloop()


if __name__ == "__main__":
    main()
