import tkinter as tk
from tkinter import messagebox
import random

# -----------------------------
# Global Variables
# -----------------------------
secret_number = 0
attempts = 0
max_number = 100

# -----------------------------
# Function to start game
# -----------------------------
def start_game():
    global secret_number, attempts, max_number

    difficulty = difficulty_var.get()
    if difficulty == "Easy":
        max_number = 50
        root.configure(bg="#c8f7c5")  # light green
    elif difficulty == "Medium":
        max_number = 100
        root.configure(bg="#c5e7f7")  # light blue
    elif difficulty == "Hard":
        max_number = 200
        root.configure(bg="#f7d1c5")  # light orange
    else:
        max_number = 100
        root.configure(bg="#f0f4f7")

    secret_number = random.randint(1, max_number)
    attempts = 0
    guess_entry.delete(0, tk.END)
    feedback_label.config(text=f"🤔 Guess a number between 1 and {max_number}", fg="black")
    difficulty_frame.pack_forget()
    game_frame.pack(pady=10)

# -----------------------------
# Function to check guess
# -----------------------------
def check_guess():
    global attempts
    user_input = guess_entry.get()

    if not user_input.isdigit():
        messagebox.showwarning("Invalid Input", "Please enter a valid number!")
        return

    guess = int(user_input)
    attempts += 1

    if guess < secret_number:
        feedback_label.config(text="📉 Too low! Try again.", fg="blue")
    elif guess > secret_number:
        feedback_label.config(text="📈 Too high! Try again.", fg="orange")
    else:
        feedback_label.config(text=f"🎉 Correct! You guessed {secret_number} in {attempts} attempts!", fg="green")
        messagebox.showinfo("Congratulations!", f"You guessed the number {secret_number} correctly in {attempts} attempts!")
        reset_game()

# -----------------------------
# Function to reset game
# -----------------------------
def reset_game():
    difficulty_frame.pack(pady=10)
    game_frame.pack_forget()
    guess_entry.delete(0, tk.END)
    feedback_label.config(text="Select difficulty to start!", fg="black")
    root.configure(bg="#f0f4f7")

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Number Guessing Game 🎯")
root.geometry("400x400")
root.resizable(False, False)
root.configure(bg="#f0f4f7")

# Title
title_label = tk.Label(root, text="🎮 Number Guessing Game", font=("Arial", 16, "bold"), bg="#f0f4f7", fg="#333")
title_label.pack(pady=15)

# Difficulty Selection
difficulty_var = tk.StringVar(value="Medium")
difficulty_frame = tk.Frame(root, bg="#f0f4f7")
difficulty_label = tk.Label(difficulty_frame, text="Select Difficulty:", font=("Arial", 12), bg="#f0f4f7")
difficulty_label.pack(side="left", padx=5)
for level in ["Easy", "Medium", "Hard"]:
    tk.Radiobutton(difficulty_frame, text=level, variable=difficulty_var, value=level,
                   font=("Arial", 11), bg="#f0f4f7").pack(side="left", padx=5)
difficulty_frame.pack(pady=10)

# Start Button
start_button = tk.Button(root, text="Start Game", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                         relief="solid", bd=2, padx=10, pady=5, command=start_game)
start_button.pack(pady=5)

# Game Frame (hidden until difficulty selected)
game_frame = tk.Frame(root, bg="#f0f4f7")

# Entry Box
guess_entry = tk.Entry(game_frame, font=("Arial", 12), justify="center", width=15, relief="solid", bd=2)
guess_entry.pack(pady=10)
guess_entry.focus()

# Guess Button
guess_button = tk.Button(game_frame, text="Check Guess", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                         relief="solid", bd=2, padx=10, pady=5, command=check_guess)
guess_button.pack(pady=10)

# Reset Button
reset_button = tk.Button(game_frame, text="Play Again", font=("Arial", 12, "bold"), bg="#2196F3", fg="white",
                         relief="solid", bd=2, padx=10, pady=5, command=reset_game)
reset_button.pack(pady=5)

# Feedback Label
feedback_label = tk.Label(root, text="Select difficulty to start!", font=("Arial", 12), bg="#f0f4f7", fg="black")
feedback_label.pack(pady=20)

# Footer
footer_label = tk.Label(root, text="Developed by Lavanya 💻", font=("Arial", 9), bg="#f0f4f7", fg="gray")
footer_label.pack(side="bottom", pady=5)

# Run App
root.mainloop()
