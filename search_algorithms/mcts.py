import math
import random
from typing import List, Optional, Any

from game_state import GameState


class MCTSNode:

    def __init__(self, state: GameState, parent: Optional['MCTSNode'] = None, move=None):
        self.state = state
        self.parent = parent
        self.move = move
        self.children: List['MCTSNode'] = []
        self.visits: int = 0
        self.wins: float = 0.0
        self.untried_moves = state.get_legal_moves()

    def is_fully_expanded(self) -> bool:
        return len(self.untried_moves) == 0

    def uct_score(self, exploration_constant: float = math.sqrt(2)) -> float:
        if self.visits == 0:
            return float('inf')
        exploitation = self.wins / self.visits
        exploration = exploration_constant * math.sqrt(
            math.log(self.parent.visits) / self.visits
        )
        return exploitation + exploration

    def best_child(self, exploration_constant: float = math.sqrt(2)) -> 'MCTSNode':
        return max(self.children, key=lambda c: c.uct_score(exploration_constant))

    def expand(self) -> 'MCTSNode':
        move = self.untried_moves.pop()
        child_state = self.state.apply_move(move)
        child = MCTSNode(child_state, parent=self, move=move)
        self.children.append(child)
        return child

    def backpropagate(self, result: float):
        self.visits += 1
        self.wins += result
        if self.parent:
            self.parent.backpropagate(result)


def mcts_rollout(state: GameState) -> float:
    current = state
    is_max = True
    while not current.is_terminal():
        moves = current.get_legal_moves()
        move = random.choice(moves)
        current = current.apply_move(move)
        is_max = not is_max
    return current.utility(True)


def mcts(
    root_state: GameState,
    num_iterations: int = 1000,
    exploration_constant: float = math.sqrt(2)
) -> Any:
    root = MCTSNode(root_state)

    for _ in range(num_iterations):
        node = root
        while node.is_fully_expanded() and node.children:
            node = node.best_child(exploration_constant)

        if not node.state.is_terminal() and not node.is_fully_expanded():
            node = node.expand()

        result = mcts_rollout(node.state)

        node.backpropagate(result)

    best = max(root.children, key=lambda c: c.visits)
    return best.move
