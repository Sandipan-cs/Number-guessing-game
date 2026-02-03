import tkinter as tk
from tkinter import messagebox
import random

def check_guess():
    try:
        guess = int(entry.get())
    except ValueError:
        status_label.config(text="Please enter a valid number.")
        return
    global attempts_left
    attempts_left -= 1
    if guess == random_number:
        messagebox.showinfo("Result", "You have guessed the correct number!")
        root.destroy()
    else:
        if attempts_left > 0:
            status_label.config(
                text=f"Wrong guess! Attempts left: {attempts_left}")
        else:
            messagebox.showinfo("Game Over",
                                f"Game over! The correct number was {random_number}")
            root.destroy()

def restart_game():
    global random_number, attempts_left
    random_number = random.randint(0, 10)
    attempts_left = 3
    status_label.config(text="Guess a number from 0 to 10.")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("350x150")

random_number = random.randint(0, 10)
attempts_left = 3

instruction_label = tk.Label(root, text="Enter a number between 0 and 10:")
instruction_label.pack()

entry = tk.Entry(root)
entry.pack()

guess_button = tk.Button(root, text="Guess", command=check_guess)
guess_button.pack()

status_label = tk.Label(root, text="Guess a number from 0 to 10.")
status_label.pack()

restart_button = tk.Button(root, text="Restart", command=restart_game)
restart_button.pack()

root.mainloop()
