def print_board(board):
    for i in range(9):
        for j in range(9):
            print(board[i][j], end=" ")
        print()


def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None


def is_valid(board, num, pos):
    row, col = pos

    # Check row
    if num in board[row]:
        return False

    # Check column
    if num in [board[i][col] for i in range(9)]:
        return False

    # Check box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num:
                return False

    return True


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True  # Solved

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0  # Backtrack

    return False


def read_board_from_input():
    print("Enter the Sudoku puzzle row by row. Use 0 for empty cells.")
    board = []
    for i in range(9):
        while True:
            try:
                row = list(map(int, input(f"Row {i+1}: ").split()))
                if len(row) != 9 or any(n < 0 or n > 9 for n in row):
                    raise ValueError
                board.append(row)
                break
            except ValueError:
                print("Invalid input. Please enter 9 integers between 0 and 9 separated by spaces.")
    return board


if __name__ == "__main__":
    board = read_board_from_input()
    print("\nOriginal board:")
    print_board(board)

    if solve(board):
        print("\nSolved board:")
        print_board(board)
    else:
        print("\nNo solution exists for the given board.")
