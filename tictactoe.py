import tkinter as tk

BG, PANEL, BLUE, TEXT = "#101827", "#1e2c42", "#48c9ff", "#eff7ff"
LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


def winner(board):
    for a, b, c in LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    return "Draw" if all(board) else None


def minimax(board, computer_turn, depth=0, alpha=-100, beta=100):
    result = winner(board)

    if result:
        return {"O": 10 - depth, "X": depth - 10, "Draw": 0}[result], None

    best = -100 if computer_turn else 100
    best_move = None

    for index in range(9):
        if board[index]:
            continue

        board[index] = "O" if computer_turn else "X"
        score, _ = minimax(board, not computer_turn, depth + 1, alpha, beta)
        board[index] = ""

        if (computer_turn and score > best) or (not computer_turn and score < best):
            best, best_move = score, index

        if computer_turn:
            alpha = max(alpha, best)
        else:
            beta = min(beta, best)

        if alpha >= beta:
            break

    return best, best_move


class TicApp:
    def __init__(self, root):
        self.root = root
        root.title("Tic-Tac-Toe")
        root.configure(bg=BG)
        root.resizable(False, False)

        self.build_ui()
        self.reset()

    def build_ui(self):
        root = self.root

        tk.Label(
            root, text="TIC-TAC-TOE", bg=BG, fg=BLUE,
            font=("Segoe UI", 24, "bold")
        ).pack(pady=(16, 8))

        self.mode = tk.StringVar(value="VS COMPUTER")
        tk.OptionMenu(
            root, self.mode, "VS COMPUTER", "2 PLAYERS",
            command=lambda _: self.reset()
        ).pack(pady=4)

        self.status = tk.Label(root, bg=BG, fg=TEXT, font=("Segoe UI", 12))
        self.status.pack(pady=6)

        frame = tk.Frame(root, bg=BG)
        frame.pack(padx=15)
        self.buttons = []

        for i in range(9):
            b = tk.Button(
                frame, text="", width=4, height=2, font=("Segoe UI", 27, "bold"),
                bg=PANEL, fg=BLUE, relief="flat", command=lambda n=i: self.play(n)
            )
            b.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(b)

        tk.Button(
            root, text="NEW GAME", command=self.reset, bg=BLUE,
            relief="flat", font=("Segoe UI", 11, "bold"), padx=25
        ).pack(pady=16)

    def reset(self):
        self.board = [""] * 9
        self.turn = "X"
        self.finished = False

        for b in self.buttons:
            b.config(text="", fg=BLUE)

        self.status.config(text="X goes first")

    def play(self, i):
        if self.finished or self.board[i]:
            return

        self.put(i, self.turn)

        if self.check():
            return

        if self.mode.get() == "VS COMPUTER":
            _, next_index = minimax(self.board, True)

            if next_index is not None:
                self.put(next_index, "O")
                self.check()

        else:
            self.turn = "O" if self.turn == "X" else "X"
            self.status.config(text=f"{self.turn}'s turn")

    def put(self, i, symbol):
        self.board[i] = symbol
        self.buttons[i].config(text=symbol, fg=BLUE if symbol == "X" else "#fba978")

    def check(self):
        result = winner(self.board)

        if result:
            self.finished = True
            self.status.config(text="It's a draw!" if result == "Draw" else f"{result} wins!")
            return True

        return False



if __name__ == "__main__":
    window = tk.Tk()
    TicApp(window)
    window.mainloop()
