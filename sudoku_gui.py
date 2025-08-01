import tkinter as tk
from tkinter import messagebox

# ------------------- Solver Functions -------------------
def is_valid(board, num, pos):
    row, col = pos

    if num in board[row]:
        return False

    if num in [board[i][col] for i in range(9)]:
        return False

    box_x = col // 3
    box_y = row // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False

# ------------------- GUI Functions -------------------
def get_board():
    board = []
    for row in entries:
        current_row = []
        for entry in row:
            val = entry.get()
            if val == "":
                current_row.append(0)
            else:
                try:
                    num = int(val)
                    if num < 0 or num > 9:
                        raise ValueError
                    current_row.append(num)
                except:
                    messagebox.showerror("Invalid Input", "Please enter numbers between 0 and 9 only.")
                    return None
        board.append(current_row)
    return board

def set_board(board):
    for i in range(9):
        for j in range(9):
            entries[i][j].delete(0, tk.END)
            entries[i][j].insert(0, str(board[i][j]))

def solve_puzzle():
    board = get_board()
    if board is None:
        return
    if solve(board):
        set_board(board)
    else:
        messagebox.showinfo("No Solution", "This puzzle has no solution.")

def clear_board():
    for row in entries:
        for entry in row:
            entry.delete(0, tk.END)

# ------------------- GUI Setup -------------------
root = tk.Tk()
root.title("Sudoku Solver")
entries = []

for i in range(9):
    row_entries = []
    for j in range(9):
        entry = tk.Entry(root, width=2, font=('Arial', 18), justify="center")
        entry.grid(row=i, column=j, padx=2, pady=2)
        row_entries.append(entry)
    entries.append(row_entries)

btn_frame = tk.Frame(root)
btn_frame.grid(row=9, column=0, columnspan=9, pady=10)

solve_btn = tk.Button(btn_frame, text="Solve", command=solve_puzzle)
solve_btn.pack(side=tk.LEFT, padx=10)

clear_btn = tk.Button(btn_frame, text="Clear", command=clear_board)
clear_btn.pack(side=tk.LEFT, padx=10)

root.mainloop()
