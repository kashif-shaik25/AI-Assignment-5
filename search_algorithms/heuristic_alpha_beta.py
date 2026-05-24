import math
from typing import Tuple, Any, Optional

from game_state import GameState


def heuristic_alpha_beta(
    state: GameState,
    depth: int,
    alpha: float,
    beta: float,
    is_maximizing: bool,
    order_moves: bool = True
) -> Tuple[float, Optional[Any]]:
    if state.is_terminal():
        return state.utility(is_maximizing), None
    if depth == 0:
        return state.heuristic_eval(is_maximizing), None

    moves = state.get_legal_moves()

    if order_moves:
        def quick_score(move):
            child = state.apply_move(move)
            return child.heuristic_eval(is_maximizing)
        moves = sorted(moves, key=quick_score, reverse=is_maximizing)

    best_move: Optional[Any] = None

    if is_maximizing:
        val = -math.inf
        for move in moves:
            child = state.apply_move(move)
            child_val, _ = heuristic_alpha_beta(
                child, depth - 1, alpha, beta, False, order_moves
            )
            if child_val > val:
                val, best_move = child_val, move
            alpha = max(alpha, val)
            if beta <= alpha:
                break
    else:
        val = math.inf
        for move in moves:
            child = state.apply_move(move)
            child_val, _ = heuristic_alpha_beta(
                child, depth - 1, alpha, beta, True, order_moves
            )
            if child_val < val:
                val, best_move = child_val, move
            beta = min(beta, val)
            if beta <= alpha:
                break

    return val, best_move


def iterative_deepening_alpha_beta(
    state: GameState,
    max_depth: int
) -> Tuple[float, Optional[Any]]:
    best_val, best_move = 0.0, None
    for d in range(1, max_depth + 1):
        best_val, best_move = heuristic_alpha_beta(
            state, d, -math.inf, math.inf, True
        )
    return best_val, best_move
