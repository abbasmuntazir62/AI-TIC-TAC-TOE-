#AI TIC TAC TOE GAME 
import tkinter as tk
from tkinter import messagebox
import math
import random

# Create main game window
window = tk.Tk()
window.title("🤖 AI Tic-Tac-Toe")
window.configure(bg="#121212")

# Game board (9 cells)
board = [' ' for _ in range(9)]
buttons = []

# Default difficulty level
difficulty = tk.StringVar(value="Medium")

# Function to check if a player has won
def check_winner(b, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(b[i] == player for i in cond) for cond in win_conditions)

# Minimax algorithm for AI (perfect play)
def minimax(b, depth, is_maximizing):
    if check_winner(b, 'O'): return 1
    if check_winner(b, 'X'): return -1
    if ' ' not in b: return 0

    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                best = max(best, minimax(b, depth + 1, False))
                b[i] = ' '
        return best
    else:
        best = math.inf
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                best = min(best, minimax(b, depth + 1, True))
                b[i] = ' '
        return best

# AI move decision (with difficulty control)
def best_move():
    level = difficulty.get()

    # Adjust chance for AI to play random move
    if level == "Easy":
        chance_random = 0.7
    elif level == "Medium":
        chance_random = 0.4
    else:
        chance_random = 0.1

    # Random move (to make AI less perfect)
    if random.random() < chance_random:
        empty_cells = [i for i in range(9) if board[i] == ' ']
        return random.choice(empty_cells)

    # Otherwise, use Minimax to find best move
    best_val = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            move_val = minimax(board, 0, False)
            board[i] = ' '
            if move_val > best_val:
                best_val = move_val
                move = i
    return move

# Handle player's click
def on_click(i):
    if board[i] == ' ':
        # Player move
        board[i] = 'X'
        buttons[i].config(text='X', state='disabled',
                          fg="#00FFFF", bg="#1E1E1E", disabledforeground="#00FFFF")

        # Check if player won
        if check_winner(board, 'X'):
            messagebox.showinfo("Game Over", "🎉 You Win!")
            reset_board()
            return

        # Check for draw
        if ' ' not in board:
            messagebox.showinfo("Game Over", "🤝 It's a Draw!")
            reset_board()
            return

        # AI move
        ai = best_move()
        board[ai] = 'O'
        buttons[ai].config(text='O', state='disabled',
                           fg="#FF4C4C", bg="#1E1E1E", disabledforeground="#FF4C4C")

        # Check if AI won
        if check_winner(board, 'O'):
            messagebox.showinfo("Game Over", "💻 AI Wins!")
            reset_board()
        elif ' ' not in board:
            messagebox.showinfo("Game Over", "🤝 It's a Draw!")
            reset_board()

# Reset the board for a new game
def reset_board():
    global board
    board = [' ' for _ in range(9)]
    for b in buttons:
        b.config(text=' ', state='normal', bg="#1E1E1E", fg="#FFFFFF")

# Button hover effect
def on_enter(e):
    btn = e.widget
    if btn["state"] == "normal" and btn["text"] == ' ':
        btn["bg"] = "#00FFFF"
        btn["fg"] = "#121212"

# Button hover leave effect
def on_leave(e):
    btn = e.widget
    if btn["state"] == "normal" and btn["text"] == ' ':
        btn["bg"] = "#1E1E1E"
        btn["fg"] = "#FFFFFF"

# Title label
title_label = tk.Label(window, text="🤖 AI Tic-Tac-Toe",
                       font=("Consolas", 28, "bold"),
                       bg="#121212", fg="#00FFFF")
title_label.grid(row=0, column=0, columnspan=3, pady=(20, 10))

# Difficulty selector label
difficulty_label = tk.Label(window, text="Select Difficulty:",
                            font=("Consolas", 14), bg="#121212", fg="#BBBBBB")
difficulty_label.grid(row=1, column=0, columnspan=3)

# Dropdown for difficulty
difficulty_menu = tk.OptionMenu(window, difficulty, "Easy", "Medium", "Hard")
difficulty_menu.config(font=("Consolas", 12), bg="#00FFFF", fg="#121212",
                       relief="flat", width=10)
difficulty_menu.grid(row=2, column=0, columnspan=3, pady=(0, 10))

# Create 9 Tic-Tac-Toe buttons
for i in range(9):
    btn = tk.Button(window, text=' ', font=('Consolas', 28, 'bold'),
                    width=4, height=1, bg="#1E1E1E", fg="#FFFFFF",
                    activebackground="#292929", relief="flat",
                    command=lambda i=i: on_click(i))
    btn.grid(row=(i//3)+3, column=i%3, padx=10, pady=10)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    buttons.append(btn)

# Restart button
restart_btn = tk.Button(window, text="🔄 Restart",
                        font=("Consolas", 16, "bold"),
                        bg="#00FFFF", fg="#121212",
                        activebackground="#00CED1", activeforeground="#121212",
                        relief="flat", width=10, command=reset_board)
restart_btn.grid(row=6, column=0, columnspan=3, pady=20)

# Footer text
footer = tk.Label(window, text="Created with ❤ ",
                  font=("Consolas", 12), bg="#121212", fg="#888")
footer.grid(row=7, column=0, columnspan=3, pady=(0, 15))

# Start the game
window.mainloop()
