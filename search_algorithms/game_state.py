from abc import ABC, abstractmethod
from typing import List, Any, Optional, Tuple


class GameState(ABC):

    @abstractmethod
    def get_legal_moves(self) -> List[Any]:
        pass

    @abstractmethod
    def apply_move(self, move: Any) -> 'GameState':
        pass

    @abstractmethod
    def is_terminal(self) -> bool:
        pass

    @abstractmethod
    def utility(self, maximizing_player: bool) -> float:
        pass

    @abstractmethod
    def heuristic_eval(self, maximizing_player: bool) -> float:
        pass
