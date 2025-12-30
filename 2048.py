import random

SIZE = 4
TARGET = 2048

def new_board():
    board = [[0] * SIZE for _ in range(SIZE)]
    add_tile(board)
    add_tile(board)
    return board

def add_tile(board):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 4 if random.random() < 0.1 else 2

def print_board(board):
    print("\n" + "-" * 21)
    for row in board:
        print("|", end="")
        for val in row:
            print(f"{val:4}" if val else "   .", end="")
        print(" |")
    print("-" * 21)

def compress(row):
    new = [x for x in row if x != 0]
    new += [0] * (SIZE - len(new))
    return new

def merge(row):
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
    return row

def move_left(board):
    moved = False
    for i in range(SIZE):
        original = board[i][:]
        row = compress(board[i])
        row = merge(row)
        board[i] = compress(row)
        if board[i] != original:
            moved = True
    return moved

def rotate(board):
    return [list(row) for row in zip(*board[::-1])]

def move(board, direction):
    moved = False
    for _ in range(direction):
        board[:] = rotate(board)
    moved = move_left(board)
    for _ in range((4 - direction) % 4):
        board[:] = rotate(board)
    return moved

def can_move(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return True
            if c < SIZE - 1 and board[r][c] == board[r][c + 1]:
                return True
            if r < SIZE - 1 and board[r][c] == board[r + 1][c]:
                return True
    return False

def check_win(board):
    return any(TARGET in row for row in board)

def main():
    board = new_board()

    while True:
        print_board(board)

        if check_win(board):
            print("🎉 You reached 2048! You win!")
            break

        if not can_move(board):
            print("💀 Game Over! No more moves.")
            break

        move_input = input("Move (W/A/S/D, Q to quit): ").lower()

        if move_input == "q":
            break

        directions = {"a": 0, "w": 1, "d": 2, "s": 3}

        if move_input in directions:
            if move(board, directions[move_input]):
                add_tile(board)
        else:
            print("Invalid input!")

if __name__ == "__main__":
    main()
