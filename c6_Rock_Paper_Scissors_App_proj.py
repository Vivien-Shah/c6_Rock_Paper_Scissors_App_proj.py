'''Write a Python Program to create an application to play a rock paper scissor game between a user 
and the computer, using the Python Tkinter Library'''

import tkinter as tk
import random

# Function to determine the winner
def play_game(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    
    # Game Logic
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"
    
    # Update result label
    label_result.config(text=f"Computer chose: {computer_choice}\n{result}")

# Setup the main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("350x250")

# UI Elements
label_instruction = tk.Label(root, text="Select your move:", font=("Arial", 12, "bold"))
label_instruction.pack(pady=15)

# Buttons for User Input
btn_rock = tk.Button(root, text="Rock", width=12, bg="lightgrey", 
                     command=lambda: play_game("Rock"))
btn_rock.pack(pady=5)

btn_paper = tk.Button(root, text="Paper", width=12, bg="lightgrey", 
                      command=lambda: play_game("Paper"))
btn_paper.pack(pady=5)

btn_scissors = tk.Button(root, text="Scissors", width=12, bg="lightgrey", 
                         command=lambda: play_game("Scissors"))
btn_scissors.pack(pady=5)

# Label to display result
label_result = tk.Label(root, text="", font=("Arial", 10, "italic"), fg="blue")
label_result.pack(pady=15)

# Start the application
root.mainloop()

    
    