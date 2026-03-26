class TicTacToe:
    def __init__(self):
        self.board = [" "] * 9
        self.current_player = "X"

    def print_board(self):
        for i in range(3):
            print("|".join(self.board[i*3:(i+1)*3]))
            if i < 2:
                print("-----")

    def is_winner(self, player):
        win_conditions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        return any(all(self.board[i] == player for i in condition) for condition in win_conditions)

    def is_full(self):
        return " " not in self.board

    def minimax(self, board, depth, is_maximizing):
        if self.is_winner("X"):
            return -1
        if self.is_winner("O"):
            return 1
        if self.is_full():
            return 0

        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if board[i] == " ":
                    board[i] = "O"
                    score = self.minimax(board, depth + 1, False)
                    board[i] = " "
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if board[i] == " ":
                    board[i] = "X"
                    score = self.minimax(board, depth + 1, True)
                    board[i] = " "
                    best_score = min(score, best_score)
            return best_score

    def best_move(self):
        best_score = -float('inf')
        move = 0
        for i in range(9):
            if self.board[i] == " ":
                self.board[i] = "O"
                score = self.minimax(self.board, 0, False)
                self.board[i] = " "
                if score > best_score:
                    best_score = score
                    move = i
        return move

    def play(self):
        while True:
            self.print_board()
            if self.is_winner("O"):
                print("Player O wins!")
                break
            elif self.is_full():
                print("It's a tie!")
                break

            player_move = int(input("Player X, enter your move (1-9): ")) - 1
            if self.board[player_move] == " ":
                self.board[player_move] = "X"
            else:
                print("Invalid move!")
                continue

            if self.is_winner("X"):
                self.print_board()
                print("Player X wins!")
                break

            if not self.is_full():
                ai_move = self.best_move()
                self.board[ai_move] = "O"

# To play the game
# game = TicTacToe()
# game.play()