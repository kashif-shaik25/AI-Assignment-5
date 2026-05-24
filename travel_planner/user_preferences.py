from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class UserPreferences:
    destinations: List[str]
    num_days: int
    budget_tier: str
    travel_style: str
    dietary_restrictions: List[str]
    interests: List[str]
    group_size: int = 1
    preferred_seasons: Optional[List[str]] = field(default_factory=list)
