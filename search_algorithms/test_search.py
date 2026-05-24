import math
import unittest

from tictactoe import TicTacToe
from minimax import minimax
from alpha_beta import alpha_beta
from heuristic_alpha_beta import heuristic_alpha_beta, iterative_deepening_alpha_beta
from mcts import mcts


class TestSearchAlgorithms(unittest.TestCase):

    def _near_win_state(self):
        board = ['X', 'O', 'X',
                 'X', 'O', None,
                 None, None, 'O']
        return TicTacToe(board, 'X')

    def test_minimax_wins_immediately(self):
        state = self._near_win_state()
        val, move = minimax(state, depth=9, is_maximizing=True)
        self.assertEqual(move, 6)
        self.assertEqual(val, 1.0)

    def test_minimax_empty_board_returns_move(self):
        state = TicTacToe()
        val, move = minimax(state, depth=9, is_maximizing=True)
        self.assertIn(move, range(9))

    def test_alpha_beta_same_as_minimax(self):
        state = TicTacToe()
        mm_val, mm_move = minimax(state, 6, True)
        ab_val, ab_move = alpha_beta(state, 6, -math.inf, math.inf, True)
        self.assertAlmostEqual(mm_val, ab_val, places=5)

    def test_alpha_beta_prunes_near_win(self):
        state = self._near_win_state()
        val, move = alpha_beta(state, 9, -math.inf, math.inf, True)
        self.assertEqual(move, 6)

    def test_heuristic_ab_returns_valid_move(self):
        state = TicTacToe()
        val, move = heuristic_alpha_beta(state, 3, -math.inf, math.inf, True)
        self.assertIn(move, range(9))
        self.assertIsInstance(val, float)

    def test_iterative_deepening_returns_move(self):
        state = TicTacToe()
        val, move = iterative_deepening_alpha_beta(state, max_depth=5)
        self.assertIn(move, range(9))

    def test_mcts_returns_valid_move(self):
        state = TicTacToe()
        move = mcts(state, num_iterations=500)
        self.assertIn(move, range(9))

    def test_mcts_wins_immediately(self):
        state = self._near_win_state()
        move = mcts(state, num_iterations=200)
        self.assertEqual(move, 6)

    def test_terminal_utility(self):
        board = ['X', 'X', 'X', None, None, None, None, None, None]
        state = TicTacToe(board, 'O')
        self.assertTrue(state.is_terminal())
        self.assertEqual(state.utility(True), 1.0)


if __name__ == '__main__':
    unittest.main()
