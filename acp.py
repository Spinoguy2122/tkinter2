import tkinter as tk
import random

def play(user_choice):
    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)
    

    user_label.config(text=f"You chose: {user_choice}")
    computer_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "Computer wins!"
    
    result_label.config(text=result)



root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("350x300")
root.config(bg="#e8f0fe")

title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"), bg="#e8f0fe")
title_label.pack(pady=10)


user_label = tk.Label(root, text="You chose: ", font=("Arial", 12), bg="#e8f0fe")
user_label.pack(pady=5)

computer_label = tk.Label(root, text="Computer chose: ", font=("Arial", 12), bg="#e8f0fe")
computer_label.pack(pady=5)


result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#e8f0fe")
result_label.pack(pady=10)

button_frame = tk.Frame(root, bg="#e8f0fe")
button_frame.pack(pady=20)

rock_button = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_button.grid(row=0, column=0, padx=5)

paper_button = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_button.grid(row=0, column=1, padx=5)

scissors_button = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_button.grid(row=0, column=2, padx=5)


root.mainloop()
