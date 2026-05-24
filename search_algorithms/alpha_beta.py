import math
from typing import Tuple, Any, Optional

from game_state import GameState


def alpha_beta(
    state: GameState,
    depth: int,
    alpha: float,
    beta: float,
    is_maximizing: bool
) -> Tuple[float, Optional[Any]]:
    if state.is_terminal() or depth == 0:
        return state.utility(is_maximizing), None

    best_move: Optional[Any] = None

    if is_maximizing:
        val = -math.inf
        for move in state.get_legal_moves():
            child = state.apply_move(move)
            child_val, _ = alpha_beta(child, depth - 1, alpha, beta, False)
            if child_val > val:
                val, best_move = child_val, move
            alpha = max(alpha, val)
            if beta <= alpha:
                break
    else:
        val = math.inf
        for move in state.get_legal_moves():
            child = state.apply_move(move)
            child_val, _ = alpha_beta(child, depth - 1, alpha, beta, True)
            if child_val < val:
                val, best_move = child_val, move
            beta = min(beta, val)
            if beta <= alpha:
                break

    return val, best_move
