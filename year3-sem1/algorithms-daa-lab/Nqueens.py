def print_board(board, n):
    for row in range(n):
        line = ""
        for col in range(n):
            line += "Q " if board[row] == col else ". "
        print(line.strip())
    print()

def is_safe(row, col, board):
    for i in range(row):
        if (board[i] == col or                  # same column
            board[i] - i == col - row or        # same major diagonal
            board[i] + i == col + row):         # same minor diagonal
            return False
    return True

def solve_n_queens(n):
    board = [-1] * n
    solutions = []

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if is_safe(row, col, board):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1  # backtrack

    backtrack(0)

    
    if solutions:
        print(f"Total Solutions: {len(solutions)}\n")
        for sol in solutions:
            print_board(sol, n)
    else:
        print("No solution exists for this value of n.")

if __name__ == "__main__":
    n = int(input("Enter the number of queens (n): "))
    solve_n_queens(n)
