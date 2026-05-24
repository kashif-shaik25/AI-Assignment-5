import math
from typing import Tuple, Any, Optional

from game_state import GameState


def minimax(
    state: GameState,
    depth: int,
    is_maximizing: bool
) -> Tuple[float, Optional[Any]]:
    if state.is_terminal() or depth == 0:
        return state.utility(is_maximizing), None

    best_move: Optional[Any] = None

    if is_maximizing:
        best_val = -math.inf
        for move in state.get_legal_moves():
            child = state.apply_move(move)
            val, _ = minimax(child, depth - 1, False)
            if val > best_val:
                best_val, best_move = val, move
    else:
        best_val = math.inf
        for move in state.get_legal_moves():
            child = state.apply_move(move)
            val, _ = minimax(child, depth - 1, True)
            if val < best_val:
                best_val, best_move = val, move

    return best_val, best_move
