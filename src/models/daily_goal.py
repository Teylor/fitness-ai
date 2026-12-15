"""DailyGoal and GoalProfile domain models."""

from dataclasses import dataclass
from typing import Optional

GOAL_PROFILES = ("bulk", "cut", "maintain")


@dataclass
class DailyGoal:
    """Daily macro goal."""

    date: str  # DD-MM-YYYY
    kcal: float
    protein: float
    carbs: float
    fat: float
    is_default: bool = False
    is_day_off: bool = False
    is_day_off_default: bool = False
    id: Optional[int] = None
    created_at: Optional[str] = None


@dataclass
class GoalProfile:
    """Macro goal for a named profile (bulk/cut/maintain) and day type."""

    profile: str  # 'bulk' | 'cut' | 'maintain'
    is_day_off: bool
    kcal: float
    protein: float
    carbs: float
    fat: float
    id: Optional[int] = None
