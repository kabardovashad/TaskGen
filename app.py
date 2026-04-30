import tkinter as tk
from tkinter import messagebox, ttk

import customtkinter as ctk

from services import TaskService


class TaskGeneratorApp(ctk.CTk):
    def __init__(self, task_service: TaskService) -> None:
        super().__init__()
        self.task_service = task_service

        self.title("Генератор случайных задач")
        self.geometry("860x620")

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        self.current_task_var = tk.StringVar(value="Текущая задача: ещё не сгенерирована")
        self.filter_var = tk.StringVar(value="Все категории")
        self.custom_category_var = tk.StringVar(value=TaskService.CATEGORIES[0])
        self.total_var = tk.StringVar(value="")

        self._build_ui()
        self._refresh_history()

    def _build_ui(self) -> None:
        top_frame = ctk.CTkFrame(self)
        top_frame.pack(fill="x", padx=16, pady=12)

        title_label = ctk.CTkLabel(
            top_frame,
            text="Генератор случайных задач",
            font=ctk.CTkFont(size=24, weight="bold"),
        )
        title_label.pack(anchor="w", padx=8, pady=(8, 12))

        current_label = ctk.CTkLabel(
            top_frame,
            textvariable=self.current_task_var,
            font=ctk.CTkFont(size=16),
        )
        current_label.pack(anchor="w", padx=8, pady=(0, 12))

        generate_button = ctk.CTkButton(
            top_frame,
            text="Сгенерировать задачу",
            command=self._on_generate_clicked,
        )
        generate_button.pack(anchor="w", padx=8, pady=(0, 8))

        filter_frame = ctk.CTkFrame(self)
        filter_frame.pack(fill="x", padx=16, pady=8)

        filter_label = ctk.CTkLabel(filter_frame, text="Фильтр по категории:")
        filter_label.pack(side="left", padx=(8, 10), pady=10)

        filter_values = ["Все категории", *TaskService.CATEGORIES]
        filter_menu = ctk.CTkOptionMenu(
            filter_frame,
            values=filter_values,
            variable=self.filter_var,
            command=lambda _: self._refresh_history(),
        )
        filter_menu.pack(side="left", padx=(0, 8), pady=10)

        clear_button = ctk.CTkButton(
            filter_frame,
            text="Очистить историю",
            command=self._on_clear_history_clicked,
            fg_color="#b33a3a",
            hover_color="#8f2f2f",
        )
        clear_button.pack(side="right", padx=8, pady=10)

        history_frame = ctk.CTkFrame(self)
        history_frame.pack(fill="both", expand=True, padx=16, pady=8)

        columns = ("task_text", "category", "generated_at")
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=12)
        self.history_tree.heading("task_text", text="Задача")
        self.history_tree.heading("category", text="Категория")
        self.history_tree.heading("generated_at", text="Время генерации")
        self.history_tree.column("task_text", width=360, anchor="w")
        self.history_tree.column("category", width=140, anchor="center")
        self.history_tree.column("generated_at", width=180, anchor="center")
        self.history_tree.pack(fill="both", expand=True, padx=8, pady=8)

        custom_frame = ctk.CTkFrame(self)
        custom_frame.pack(fill="x", padx=16, pady=(0, 12))

        custom_label = ctk.CTkLabel(custom_frame, text="Добавить свою задачу:")
        custom_label.pack(anchor="w", padx=8, pady=(8, 6))

        controls_row = ctk.CTkFrame(custom_frame, fg_color="transparent")
        controls_row.pack(fill="x", padx=8, pady=(0, 10))

        self.custom_task_entry = ctk.CTkEntry(
            controls_row,
            placeholder_text="Введите текст задачи",
            width=420,
        )
        self.custom_task_entry.pack(side="left", padx=(0, 8))

        category_menu = ctk.CTkOptionMenu(
            controls_row,
            values=TaskService.CATEGORIES,
            variable=self.custom_category_var,
            width=140,
        )
        category_menu.pack(side="left", padx=(0, 8))

        add_button = ctk.CTkButton(
            controls_row,
            text="Добавить задачу",
            command=self._on_add_custom_task_clicked,
        )
        add_button.pack(side="left")

        total_label = ctk.CTkLabel(self, textvariable=self.total_var)
        total_label.pack(anchor="e", padx=20, pady=(0, 10))

    def _on_generate_clicked(self) -> None:
        entry = self.task_service.generate_task()
        self.current_task_var.set(f"Текущая задача: {entry.task_text} ({entry.category})")
        self._refresh_history()

    def _on_add_custom_task_clicked(self) -> None:
        task_text = self.custom_task_entry.get()
        category = self.custom_category_var.get()
        try:
            self.task_service.add_custom_task(task_text, category)
        except ValueError as error:
            messagebox.showerror("Ошибка", str(error))
            return

        self.custom_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", "Задача успешно добавлена")

    def _on_clear_history_clicked(self) -> None:
        if not messagebox.askyesno("Подтверждение", "Вы действительно хотите очистить историю?"):
            return
        self.task_service.clear_history()
        self.current_task_var.set("Текущая задача: ещё не сгенерирована")
        self._refresh_history()

    def _refresh_history(self) -> None:
        for row in self.history_tree.get_children():
            self.history_tree.delete(row)

        selected_category = self.filter_var.get()
        filtered_items = self.task_service.filter_history(selected_category)

        for entry in filtered_items:
            self.history_tree.insert(
                "",
                "end",
                values=(entry.task_text, entry.category, entry.generated_at),
            )

        self.total_var.set(f"Всего сгенерировано задач: {len(self.task_service.history)}")
