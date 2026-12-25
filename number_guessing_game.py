import random
import tkinter as tk
from tkinter import ttk

MIN_NUM = 1
MAX_NUM = 100


class NumberGuessingApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Number Guessing Game — Task 02")
        self.root.geometry("420x300")
        self.root.resizable(False, False)

        style = ttk.Style()
        style.theme_use("clam")

        container = ttk.Frame(root, padding=20)
        container.pack(fill="both", expand=True)

        ttk.Label(
            container,
            text="Number Guessing Game",
            font=("Segoe UI", 15, "bold"),
        ).pack(anchor="w")

        ttk.Label(
            container,
            text=f"Guess a number between {MIN_NUM} and {MAX_NUM}.",
            foreground="#555555",
        ).pack(anchor="w", pady=(2, 14))

        row = ttk.Frame(container)
        row.pack(fill="x")

        self.guess_var = tk.StringVar()
        self.entry = ttk.Entry(row, textvariable=self.guess_var, font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entry.focus()

        self.guess_btn = ttk.Button(row, text="Guess", command=self.check_guess)
        self.guess_btn.pack(side="left")

        self.feedback_var = tk.StringVar(value="Enter your first guess.")
        ttk.Label(
            container,
            textvariable=self.feedback_var,
            font=("Segoe UI", 10, "bold"),
            wraplength=375,
        ).pack(anchor="w", pady=(14, 8))

        self.attempts_var = tk.StringVar(value="Attempts: 0")
        ttk.Label(container, textvariable=self.attempts_var).pack(anchor="w")

        self.history_var = tk.StringVar(value="Guesses: —")
        ttk.Label(container, textvariable=self.history_var, wraplength=375).pack(
            anchor="w", pady=(4, 14)
        )

        ttk.Button(container, text="New Game", command=self.reset_game).pack(anchor="w")

        self.root.bind("<Return>", lambda _e: self.check_guess())
        self.reset_game()

    def reset_game(self) -> None:
        self.secret = random.randint(MIN_NUM, MAX_NUM)
        self.attempts = 0
        self.history: list[int] = []
        self.game_over = False
        self.guess_var.set("")
        self.entry.state(["!disabled"])
        self.guess_btn.state(["!disabled"])
        self.feedback_var.set("New round started. Enter a number.")
        self.attempts_var.set("Attempts: 0")
        self.history_var.set("Guesses: —")
        self.entry.focus()

    def check_guess(self) -> None:
        if self.game_over:
            return

        raw = self.guess_var.get().strip()
        try:
            guess = int(raw)
        except ValueError:
            self.feedback_var.set("Please enter a valid whole number.")
            return

        if guess < MIN_NUM or guess > MAX_NUM:
            self.feedback_var.set(f"Out of range — enter a number from {MIN_NUM} to {MAX_NUM}.")
            return

        self.attempts += 1
        self.history.append(guess)
        self.attempts_var.set(f"Attempts: {self.attempts}")
        self.history_var.set("Guesses: " + ", ".join(str(x) for x in self.history))

        if guess < self.secret:
            self.feedback_var.set("Too low! Try a higher number.")
        elif guess > self.secret:
            self.feedback_var.set("Too high! Try a lower number.")
        else:
            self.feedback_var.set(f"Correct! You got {self.secret} in {self.attempts} tries.")
            self.game_over = True
            self.entry.state(["disabled"])
            self.guess_btn.state(["disabled"])

        self.guess_var.set("")
        self.entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    NumberGuessingApp(root)
    root.mainloop()
