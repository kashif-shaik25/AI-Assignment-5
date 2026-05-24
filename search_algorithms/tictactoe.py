from game_state import GameState


class TicTacToe(GameState):

    WINNING_LINES = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    def __init__(self, board=None, current_player='X'):
        self.board = board or [None] * 9
        self.current_player = current_player

    def get_legal_moves(self):
        return [i for i, cell in enumerate(self.board) if cell is None]

    def apply_move(self, move):
        new_board = self.board[:]
        new_board[move] = self.current_player
        next_player = 'O' if self.current_player == 'X' else 'X'
        return TicTacToe(new_board, next_player)

    def _winner(self):
        for line in self.WINNING_LINES:
            vals = [self.board[i] for i in line]
            if vals[0] and vals[0] == vals[1] == vals[2]:
                return vals[0]
        return None

    def is_terminal(self):
        return self._winner() is not None or None not in self.board

    def utility(self, maximizing_player: bool):
        winner = self._winner()
        if winner == 'X':
            return 1.0
        if winner == 'O':
            return -1.0
        return 0.0

    def heuristic_eval(self, maximizing_player: bool):
        score = 0
        for line in self.WINNING_LINES:
            vals = [self.board[i] for i in line]
            x_count = vals.count('X')
            o_count = vals.count('O')
            if o_count == 0:
                score += x_count ** 2
            if x_count == 0:
                score -= o_count ** 2
        return max(-1.0, min(1.0, score / 10.0))

    def display(self):
        symbols = {None: '.', 'X': 'X', 'O': 'O'}
        for row in range(3):
            print(' '.join(symbols[self.board[row * 3 + col]] for col in range(3)))
