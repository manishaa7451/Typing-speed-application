"""A 60-second typing speed test built with Python and Tkinter."""

import random
import time
import tkinter as tk
from tkinter import font


class TypingSpeedTest:
    TEST_LENGTH = 60
    BACKGROUND = "#f3f7fc"
    BLUE = "#1769d2"
    DARK_BLUE = "#124a91"
    TEXT = "#172b4d"
    MUTED = "#60738f"
    WHITE = "#ffffff"

    PARAGRAPHS = [
        "Small daily habits can lead to meaningful changes over time. Choose one task, give it your attention, and keep moving forward.",
        "A clear plan makes difficult work feel manageable. Break a large goal into simple steps and celebrate each one you complete.",
        "Technology helps people share ideas, learn new skills, and solve problems. The best tools are useful, thoughtful, and easy to understand.",
        "Reading a little each day can build focus and curiosity. It also gives you fresh words and ideas to use in your own writing.",
        "Good communication begins with listening. When we understand another point of view, we can ask better questions and make better decisions.",
    ]

    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("900x720")
        self.root.minsize(720, 650)
        self.root.configure(bg=self.BACKGROUND)

        self.default_font = font.nametofont("TkDefaultFont")
        self.default_font.configure(family="Segoe UI", size=10)
        self.root.option_add("*Font", self.default_font)

        self.remaining = self.TEST_LENGTH
        self.started_at = None
        self.timer_job = None
        self.finished = False
        self.sample_text = ""

        self._build_interface()
        self._reset_test()

    def _build_interface(self):
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(3, weight=1)

        header = tk.Frame(self.root, bg=self.BACKGROUND)
        header.grid(row=0, column=0, sticky="ew", padx=32, pady=(22, 12))
        header.grid_columnconfigure(0, weight=1)

        tk.Label(
            header,
            text="Typing Speed Test",
            bg=self.BACKGROUND,
            fg=self.TEXT,
            font=("Segoe UI", 23, "bold"),
        ).grid(row=0, column=0, sticky="w")
        tk.Label(
            header,
            text="A one-minute practice session",
            bg=self.BACKGROUND,
            fg=self.MUTED,
            font=("Segoe UI", 10),
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        self.timer_label = tk.Label(
            header,
            text="01:00",
            bg=self.BACKGROUND,
            fg=self.BLUE,
            font=("Segoe UI", 30, "bold"),
        )
        self.timer_label.grid(row=0, column=1, rowspan=2, sticky="e", padx=(16, 0))

        sample_card = self._card(self.root)
        sample_card.grid(row=1, column=0, sticky="ew", padx=32, pady=8)
        sample_card.grid_columnconfigure(0, weight=1)
        tk.Label(
            sample_card,
            text="PRACTICE TEXT",
            bg=self.WHITE,
            fg=self.BLUE,
            font=("Segoe UI", 9, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=18, pady=(14, 6))
        self.sample_label = tk.Label(
            sample_card,
            text="",
            bg=self.WHITE,
            fg=self.TEXT,
            font=("Segoe UI", 12),
            justify="left",
            anchor="w",
            wraplength=800,
        )
        self.sample_label.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 16))
        self.sample_card.bind("<Configure>", self._resize_sample_text)

        entry_header = tk.Frame(self.root, bg=self.BACKGROUND)
        entry_header.grid(row=2, column=0, sticky="ew", padx=32, pady=(14, 6))
        entry_header.grid_columnconfigure(0, weight=1)
        tk.Label(
            entry_header,
            text="Your typing",
            bg=self.BACKGROUND,
            fg=self.TEXT,
            font=("Segoe UI", 13, "bold"),
        ).grid(row=0, column=0, sticky="w")
        self.status_label = tk.Label(
            entry_header,
            text="Start typing to begin",
            bg=self.BACKGROUND,
            fg=self.MUTED,
            font=("Segoe UI", 9),
        )
        self.status_label.grid(row=0, column=1, sticky="e")

        typing_card = self._card(self.root)
        typing_card.grid(row=3, column=0, sticky="nsew", padx=32, pady=(0, 14))
        typing_card.grid_rowconfigure(0, weight=1)
        typing_card.grid_columnconfigure(0, weight=1)
        self.input_text = tk.Text(
            typing_card,
            wrap="word",
            undo=True,
            height=7,
            padx=14,
            pady=12,
            relief="flat",
            borderwidth=0,
            bg=self.WHITE,
            fg=self.TEXT,
            insertbackground=self.BLUE,
            font=("Segoe UI", 12),
            spacing1=3,
            spacing3=3,
            highlightthickness=0,
        )
        self.input_text.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)
        self.input_text.bind("<KeyRelease>", self._on_typing)
        self.input_text.bind("<Button-1>", self._focus_input)

        stats = tk.Frame(self.root, bg=self.BACKGROUND)
        stats.grid(row=4, column=0, sticky="ew", padx=32, pady=(0, 14))
        for column in range(3):
            stats.grid_columnconfigure(column, weight=1, uniform="stat")
        self.wpm_value = self._stat_card(stats, 0, "WPM")
        self.accuracy_value = self._stat_card(stats, 1, "ACCURACY")
        self.mistakes_value = self._stat_card(stats, 2, "MISTAKES")

        footer = tk.Frame(self.root, bg=self.BACKGROUND)
        footer.grid(row=5, column=0, sticky="ew", padx=32, pady=(0, 22))
        footer.grid_columnconfigure(0, weight=1)
        self.result_label = tk.Label(
            footer,
            text="",
            bg=self.BACKGROUND,
            fg=self.DARK_BLUE,
            font=("Segoe UI", 10, "bold"),
        )
        self.result_label.grid(row=0, column=0, sticky="w")

        self.restart_button = tk.Button(
            footer,
            text="Restart Test",
            command=self._reset_test,
            bg=self.BLUE,
            fg=self.WHITE,
            activebackground=self.DARK_BLUE,
            activeforeground=self.WHITE,
            relief="flat",
            borderwidth=0,
            padx=18,
            pady=9,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
        )
        self.restart_button.grid(row=0, column=1, padx=(8, 0))
        tk.Button(
            footer,
            text="Exit",
            command=self.root.destroy,
            bg="#e7edf5",
            fg=self.TEXT,
            activebackground="#d8e2ef",
            relief="flat",
            borderwidth=0,
            padx=18,
            pady=9,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
        ).grid(row=0, column=2, padx=(8, 0))

    def _card(self, parent):
        return tk.Frame(parent, bg=self.WHITE, highlightbackground="#dce5f0", highlightthickness=1)

    def _stat_card(self, parent, column, title):
        card = self._card(parent)
        card.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 6, 6 if column < 2 else 0))
        tk.Label(
            card,
            text=title,
            bg=self.WHITE,
            fg=self.MUTED,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w", padx=14, pady=(11, 0))
        value = tk.Label(
            card,
            text="0",
            bg=self.WHITE,
            fg=self.TEXT,
            font=("Segoe UI", 21, "bold"),
        )
        value.pack(anchor="w", padx=14, pady=(0, 10))
        return value

    def _resize_sample_text(self, event):
        self.sample_label.configure(wraplength=max(300, event.width - 40))

    def _focus_input(self, _event):
        if not self.finished:
            self.input_text.focus_set()

    def _on_typing(self, _event=None):
        if self.finished:
            return

        typed_text = self.input_text.get("1.0", "end-1c")
        if typed_text and self.started_at is None:
            self.started_at = time.monotonic()
            self.status_label.configure(text="Test in progress")
            self._schedule_tick()

        self._update_statistics(typed_text)

    def _schedule_tick(self):
        if not self.finished:
            self.timer_job = self.root.after(200, self._tick)

    def _tick(self):
        self.timer_job = None
        if self.finished or self.started_at is None:
            return

        elapsed = time.monotonic() - self.started_at
        self.remaining = max(0, self.TEST_LENGTH - int(elapsed))
        self.timer_label.configure(text=f"{self.remaining // 60:02d}:{self.remaining % 60:02d}")
        self._update_statistics(self.input_text.get("1.0", "end-1c"))

        if elapsed >= self.TEST_LENGTH:
            self._finish_test()
        else:
            self._schedule_tick()

    def _update_statistics(self, typed_text):
        expected = self.sample_text
        matching = sum(1 for actual, target in zip(typed_text, expected) if actual == target)
        mistakes = sum(1 for actual, target in zip(typed_text, expected) if actual != target)
        mistakes += max(0, len(typed_text) - len(expected))
        accuracy = (matching / len(typed_text) * 100) if typed_text else 0

        elapsed = time.monotonic() - self.started_at if self.started_at is not None else 0
        minutes = max(elapsed, 1) / 60
        wpm = int((matching / 5) / minutes) if typed_text else 0

        self.wpm_value.configure(text=str(wpm))
        self.accuracy_value.configure(text=f"{accuracy:.0f}%")
        self.mistakes_value.configure(text=str(mistakes))

    def _finish_test(self):
        if self.finished:
            return

        self.finished = True
        self.remaining = 0
        self.timer_label.configure(text="00:00")
        self.status_label.configure(text="Test complete")
        self.input_text.configure(state="disabled")
        self._update_statistics(self.input_text.get("1.0", "end-1c"))
        self.result_label.configure(
            text=f"Time is up! Final score: {self.wpm_value.cget('text')} WPM  |  "
            f"{self.accuracy_value.cget('text')} accuracy  |  {self.mistakes_value.cget('text')} mistakes"
        )

    def _reset_test(self):
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.remaining = self.TEST_LENGTH
        self.started_at = None
        self.finished = False
        self.sample_text = random.choice(self.PARAGRAPHS)
        self.sample_label.configure(text=self.sample_text)
        self.timer_label.configure(text="01:00")
        self.status_label.configure(text="Start typing to begin")
        self.result_label.configure(text="")
        self.wpm_value.configure(text="0")
        self.accuracy_value.configure(text="0%")
        self.mistakes_value.configure(text="0")
        self.input_text.configure(state="normal")
        self.input_text.delete("1.0", "end")
        self.input_text.focus_set()


def main():
    root = tk.Tk()
    TypingSpeedTest(root)
    root.mainloop()


if __name__ == "__main__":
    main()