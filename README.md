# Sudoku Solver

A Python-based Sudoku Solver that accepts a Sudoku puzzle either via terminal input or through a simple GUI, and solves it using backtracking.

## Features

- Accepts user input via terminal or graphical interface (GUI)
- Validates Sudoku rules (rows, columns, and 3x3 grids)
- Automatically solves Sudoku puzzles using a backtracking algorithm
- Clear, simple, and minimal GUI using Tkinter

## Requirements

Install the required package:

````bash
pip install -r requirements.txt

python sudoku_terminal.py

python sudoku_gui.py

Row 1: 5 3 0 0 7 0 0 0 0
Row 2: 6 0 0 1 9 5 0 0 0
Row 3: 0 9 8 0 0 0 0 6 0
Row 4: 8 0 0 0 6 0 0 0 3
Row 5: 4 0 0 8 0 3 0 0 1
Row 6: 7 0 0 0 2 0 0 0 6
Row 7: 0 6 0 0 0 0 2 8 0
Row 8: 0 0 0 4 1 9 0 0 5
Row 9: 0 0 0 0 8 0 0 7 9


sudoku-solver/
├── sudoku_terminal.py     # Terminal-based solver
├── sudoku_gui.py          # GUI-based solver
├── requirements.txt
└── README.md




---

### ✅ `requirements.txt`

```txt
tk
````
