import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from datetime import datetime


QUESTIONS = [
    "1. Ваше ім'я:",
    "2. Ваша спеціальність/група:",
    "3. Який предмет вам подобається найбільше і чому?",
    "4. Які технології ви хочете вивчити найближчим часом?",
]


class SurveyApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Форма опитування")
        self.geometry("920x700")
        self.minsize(820, 640)
        self.configure(bg="#eaf4ff")

        self.answer_entries: list[tk.Entry] = []
        self.status_box: tk.Text | None = None
        self.colors = {
            "page": "#eaf4ff",
            "panel": "#ffffff",
            "panel_alt": "#f6fbff",
            "line": "#c8dcff",
            "line_focus": "#2f73ff",
            "blue": "#1f6bff",
            "blue_dark": "#0d47a1",
            "blue_soft": "#dceaff",
            "text": "#0b2d66",
            "muted": "#5c739f",
            "danger": "#d83a3a",
            "danger_dark": "#bf2f2f",
        }

        self._build_ui()

    def _build_ui(self) -> None:
        page = tk.Frame(self, bg=self.colors["page"])
        page.pack(fill=tk.BOTH, expand=True, padx=30, pady=26)

        header = tk.Frame(page, bg=self.colors["blue_dark"], highlightthickness=0)
        header.pack(fill=tk.X)

        header_inner = tk.Frame(header, bg=self.colors["blue_dark"])
        header_inner.pack(fill=tk.X, padx=28, pady=22)

        title = tk.Label(
            header_inner,
            text="Опитування користувача",
            bg=self.colors["blue_dark"],
            fg="white",
            font=("Segoe UI", 25, "bold"),
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            header_inner,
            text="Лабораторна робота 3 • Qt Framework • Варіант 1",
            bg=self.colors["blue_dark"],
            fg="#d7e8ff",
            justify="left",
            font=("Segoe UI", 11),
        )
        subtitle.pack(anchor="w", pady=(5, 0))

        body = tk.Frame(
            page,
            bg=self.colors["panel"],
            highlightbackground=self.colors["line"],
            highlightthickness=1,
        )
        body.pack(fill=tk.BOTH, expand=True)

        form = tk.Frame(body, bg=self.colors["panel"])
        form.pack(fill=tk.BOTH, expand=True, padx=28, pady=24)

        section_title = tk.Label(
            form,
            text="Анкета",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 17, "bold"),
        )
        section_title.pack(anchor="w")

        section_note = tk.Label(
            form,
            text="Відповіді зберігаються у файл survey_answers.txt",
            bg=self.colors["panel"],
            fg=self.colors["muted"],
            font=("Segoe UI", 10),
        )
        section_note.pack(anchor="w", pady=(2, 14))

        for idx, question in enumerate(QUESTIONS, start=1):
            row = tk.Frame(form, bg=self.colors["panel"])
            row.pack(fill=tk.X, pady=(0, 14))

            badge = tk.Label(
                row,
                text=f"{idx:02}",
                bg=self.colors["blue_soft"],
                fg=self.colors["blue_dark"],
                font=("Segoe UI", 10, "bold"),
                width=4,
                height=2,
            )
            badge.pack(side=tk.LEFT, anchor="n", padx=(0, 12))

            field_area = tk.Frame(row, bg=self.colors["panel"])
            field_area.pack(side=tk.LEFT, fill=tk.X, expand=True)

            label = tk.Label(
                field_area,
                text=question,
                bg=self.colors["panel"],
                fg=self.colors["text"],
                font=("Segoe UI", 11, "bold"),
            )
            label.pack(anchor="w", pady=(0, 5))

            entry = tk.Entry(
                field_area,
                font=("Segoe UI", 12),
                fg=self.colors["text"],
                bg=self.colors["panel_alt"],
                insertbackground=self.colors["blue"],
                relief=tk.SOLID,
                borderwidth=1,
                highlightthickness=1,
                highlightbackground=self.colors["line"],
                highlightcolor=self.colors["line_focus"],
            )
            entry.pack(fill=tk.X, ipady=10)
            entry.bind("<FocusIn>", lambda event: event.widget.configure(bg="#ffffff"))
            entry.bind("<FocusOut>", lambda event: event.widget.configure(bg=self.colors["panel_alt"]))
            self.answer_entries.append(entry)

        actions = tk.Frame(form, bg=self.colors["panel"])
        actions.pack(fill=tk.X, pady=(2, 16))

        manage_btn = tk.Button(
            actions,
            text="Переглянути / Видалити",
            bg="white",
            fg=self.colors["blue"],
            activebackground=self.colors["blue_soft"],
            activeforeground=self.colors["blue_dark"],
            relief=tk.SOLID,
            borderwidth=1,
            highlightbackground=self.colors["line"],
            padx=18,
            pady=10,
            font=("Segoe UI", 10, "bold"),
            command=self.open_entries_window,
            cursor="hand2",
        )
        manage_btn.pack(side=tk.LEFT)

        clear_btn = tk.Button(
            actions,
            text="Очистити форму",
            bg=self.colors["panel_alt"],
            fg=self.colors["muted"],
            activebackground=self.colors["blue_soft"],
            activeforeground=self.colors["blue_dark"],
            relief=tk.SOLID,
            borderwidth=1,
            padx=18,
            pady=10,
            font=("Segoe UI", 10, "bold"),
            command=self.clear_form,
            cursor="hand2",
        )
        clear_btn.pack(side=tk.LEFT, padx=(10, 0))

        save_btn = tk.Button(
            actions,
            text="Зберегти відповіді",
            bg=self.colors["blue"],
            fg="white",
            activebackground=self.colors["blue_dark"],
            activeforeground="white",
            relief=tk.FLAT,
            padx=22,
            pady=11,
            font=("Segoe UI", 11, "bold"),
            command=self.save_survey,
            cursor="hand2",
        )
        save_btn.pack(side=tk.RIGHT)

        status_panel = tk.Frame(
            form,
            bg=self.colors["panel_alt"],
            highlightbackground=self.colors["line"],
            highlightthickness=1,
        )
        status_panel.pack(fill=tk.BOTH, expand=True)

        status_header = tk.Label(
            status_panel,
            text="Журнал",
            bg=self.colors["panel_alt"],
            fg=self.colors["blue_dark"],
            font=("Segoe UI", 11, "bold"),
        )
        status_header.pack(anchor="w", padx=14, pady=(12, 4))

        status = tk.Text(
            status_panel,
            height=6,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            fg=self.colors["text"],
            bg=self.colors["panel_alt"],
            relief=tk.FLAT,
            borderwidth=0,
            padx=14,
            pady=4,
        )
        status.insert("1.0", "Очікування дії...")
        status.configure(state=tk.DISABLED)
        status.pack(fill=tk.BOTH, expand=True, padx=0, pady=(0, 12))

        self.status_box = status

    def clear_form(self) -> None:
        for entry in self.answer_entries:
            entry.delete(0, tk.END)
        self._append_status("Форму очищено.")

    def _all_fields_filled(self) -> bool:
        return all(entry.get().strip() for entry in self.answer_entries)

    def _build_result_text(self) -> str:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            "=== Запис опитування ===",
            f"Збережено: {now}",
            "----------------------------------",
            "",
        ]

        for idx, entry in enumerate(self.answer_entries):
            lines.append(QUESTIONS[idx])
            lines.append(f"Відповідь: {entry.get().strip()}")
            lines.append("")

        return "\n".join(lines)

    @staticmethod
    def _target_output_path() -> Path:
        documents_path = Path.home() / "Documents"
        if documents_path.exists() and documents_path.is_dir():
            target_dir = documents_path / "SurveyResults"
        else:
            target_dir = Path(__file__).resolve().parent / "SurveyResults"

        target_dir.mkdir(parents=True, exist_ok=True)
        return target_dir / "survey_answers.txt"

    def _append_status(self, text: str) -> None:
        if self.status_box is None:
            return
        self.status_box.configure(state=tk.NORMAL)
        self.status_box.insert(tk.END, f"\n{text}\n")
        self.status_box.see(tk.END)
        self.status_box.configure(state=tk.DISABLED)

    def _load_entries(self) -> tuple[Path, list[str]]:
        output_path = self._target_output_path()
        if not output_path.exists():
            return output_path, []

        content = output_path.read_text(encoding="utf-8").strip()
        if not content:
            return output_path, []

        blocks = [part.strip() for part in content.split("=== Запис опитування ===") if part.strip()]
        entries = [f"=== Запис опитування ===\n{block}\n" for block in blocks]
        return output_path, entries

    @staticmethod
    def _entry_label(entry_text: str, index: int) -> str:
        lines = [line.strip() for line in entry_text.splitlines() if line.strip()]
        saved_at = next((line.replace("Збережено:", "").strip() for line in lines if line.startswith("Збережено:")), "час не вказано")
        name = "Без імені"
        for i, line in enumerate(lines):
            if line == "1. Ваше ім'я:" and i + 1 < len(lines) and lines[i + 1].startswith("Відповідь:"):
                value = lines[i + 1].replace("Відповідь:", "").strip()
                if value:
                    name = value
                break
        return f"{index + 1}. {saved_at} - {name}"

    def _write_entries(self, path: Path, entries: list[str]) -> None:
        if not entries:
            path.write_text("", encoding="utf-8")
            return

        normalized = [entry.strip() for entry in entries]
        path.write_text("\n\n".join(normalized) + "\n", encoding="utf-8")

    def open_entries_window(self) -> None:
        output_path, entries = self._load_entries()
        if not entries:
            messagebox.showinfo("Немає даних", f"Збережені відповіді не знайдено.\n\n{output_path}")
            return

        window = tk.Toplevel(self)
        window.title("Збережені відповіді")
        window.geometry("980x620")
        window.minsize(860, 540)
        window.configure(bg=self.colors["page"])

        content = tk.Frame(window, bg=self.colors["page"])
        content.pack(fill=tk.BOTH, expand=True, padx=26, pady=24)

        title = tk.Label(
            content,
            text="Збережені відповіді",
            bg=self.colors["page"],
            fg=self.colors["blue_dark"],
            font=("Segoe UI", 21, "bold"),
        )
        title.pack(anchor="w")

        path_label = tk.Label(
            content,
            text=str(output_path),
            bg=self.colors["page"],
            fg=self.colors["muted"],
            font=("Segoe UI", 9),
        )
        path_label.pack(anchor="w", pady=(3, 16))

        workspace = tk.Frame(content, bg=self.colors["page"])
        workspace.pack(fill=tk.BOTH, expand=True)

        left = tk.Frame(
            workspace,
            bg=self.colors["panel"],
            highlightbackground=self.colors["line"],
            highlightthickness=1,
        )
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 14))

        left_header = tk.Label(
            left,
            text="Записи",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 12, "bold"),
        )
        left_header.pack(anchor="w", padx=14, pady=(14, 8))

        right = tk.Frame(
            workspace,
            bg=self.colors["panel"],
            highlightbackground=self.colors["line"],
            highlightthickness=1,
        )
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        right_header = tk.Label(
            right,
            text="Вміст запису",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 12, "bold"),
        )
        right_header.pack(anchor="w", padx=14, pady=(14, 8))

        listbox = tk.Listbox(
            left,
            width=42,
            height=22,
            font=("Segoe UI", 10),
            bg=self.colors["panel_alt"],
            fg=self.colors["text"],
            selectbackground=self.colors["blue"],
            selectforeground="white",
            activestyle="none",
            relief=tk.FLAT,
            borderwidth=0,
            highlightthickness=0,
        )
        listbox.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 14))

        preview = tk.Text(
            right,
            wrap=tk.WORD,
            font=("Consolas", 10),
            fg=self.colors["text"],
            bg=self.colors["panel_alt"],
            relief=tk.FLAT,
            borderwidth=0,
            padx=14,
            pady=12,
        )
        preview.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 12))

        def refresh_list() -> None:
            listbox.delete(0, tk.END)
            for idx, item in enumerate(entries):
                listbox.insert(tk.END, self._entry_label(item, idx))

        def show_selected(_event: object | None = None) -> None:
            selected = listbox.curselection()
            if not selected:
                return
            index = selected[0]
            preview.delete("1.0", tk.END)
            preview.insert("1.0", entries[index].strip())

        def delete_selected() -> None:
            selected = listbox.curselection()
            if not selected:
                messagebox.showwarning("Немає вибору", "Оберіть запис для видалення.")
                return
            index = selected[0]
            label = self._entry_label(entries[index], index)
            ok = messagebox.askyesno("Підтвердження", f"Видалити запис?\n{label}")
            if not ok:
                return

            entries.pop(index)
            try:
                self._write_entries(output_path, entries)
            except OSError as exc:
                messagebox.showerror("Помилка", f"Не вдалося оновити файл:\n{output_path}\n\n{exc}")
                return

            preview.delete("1.0", tk.END)
            refresh_list()
            self._append_status(f"Запис видалено з файлу:\n{output_path}")
            if entries:
                listbox.selection_set(min(index, len(entries) - 1))
                show_selected()
            else:
                messagebox.showinfo("Готово", "Усі записи видалено.")
                window.destroy()

        buttons = tk.Frame(right, bg=self.colors["panel"])
        buttons.pack(fill=tk.X, padx=14, pady=(0, 14))

        delete_btn = tk.Button(
            buttons,
            text="Видалити вибраний",
            bg=self.colors["danger"],
            fg="white",
            activebackground=self.colors["danger_dark"],
            activeforeground="white",
            relief=tk.FLAT,
            padx=18,
            pady=10,
            font=("Segoe UI", 10, "bold"),
            command=delete_selected,
            cursor="hand2",
        )
        delete_btn.pack(side=tk.RIGHT)

        listbox.bind("<<ListboxSelect>>", show_selected)
        refresh_list()
        listbox.selection_set(0)
        show_selected()

    def save_survey(self) -> None:
        if not self._all_fields_filled():
            messagebox.showwarning("Неповні дані", "Будь ласка, заповніть усі поля перед збереженням.")
            return

        output_path = self._target_output_path()
        data = self._build_result_text() + "\n"

        try:
            with output_path.open("a", encoding="utf-8") as out:
                out.write(data)
        except OSError as exc:
            messagebox.showerror("Помилка", f"Не вдалося відкрити файл для збереження:\n{output_path}\n\n{exc}")
            return

        self._append_status(f"Успіх: відповіді збережено у файл:\n{output_path}")


if __name__ == "__main__":
    app = SurveyApp()
    app.mainloop()
