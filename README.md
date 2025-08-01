# Sudoku Solver

A Python-based Sudoku Solver that accepts a Sudoku puzzle either via terminal input or through a simple GUI, and solves it using backtracking.

## Features

- Accepts user input via terminal or graphical interface (GUI)
- Validates Sudoku rules (rows, columns, and 3x3 grids)
- Automatically solves Sudoku puzzles using a backtracking algorithm
- Clear, simple, and minimal GUI using Tkinter

## Requirements

Install the required package:

```bash
pip install -r requirements.txt


How to Run
Terminal Version
bash
Copy
Edit
python sudoku_terminal.py
You will be prompted to enter each row of the Sudoku puzzle using space-separated values (use 0 for empty cells).

GUI Version
bash
Copy
Edit
python sudoku_gui.py
A simple interface will appear where you can enter the Sudoku puzzle and click the Solve button to see the solution.

Example Input (Terminal)
yaml
Copy
Edit
Row 1: 5 3 0 0 7 0 0 0 0
Row 2: 6 0 0 1 9 5 0 0 0
Row 3: 0 9 8 0 0 0 0 6 0
Row 4: 8 0 0 0 6 0 0 0 3
Row 5: 4 0 0 8 0 3 0 0 1
Row 6: 7 0 0 0 2 0 0 0 6
Row 7: 0 6 0 0 0 0 2 8 0
Row 8: 0 0 0 4 1 9 0 0 5
Row 9: 0 0 0 0 8 0 0 7 9
File Structure
bash
Copy
Edit
sudoku-solver/
├── sudoku_terminal.py     # Terminal-based solver
├── sudoku_gui.py          # GUI-based solver
├── requirements.txt
└── README.md


License
This project is open-source and free to use.

yaml
Copy
Edit

---

### ✅ `requirements.txt`

```txt
tk
(tk comes with standard Python installs, but it's good to explicitly include it in some environments.)