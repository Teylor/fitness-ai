"""Daily Goal domain service."""

from dataclasses import asdict
from datetime import datetime
from typing import Optional

from src.db.models import AppSetting, DailyGoal as DailyGoalModel, GoalProfile as GoalProfileModel
from src.models.daily_goal import GOAL_PROFILES, DailyGoal, GoalProfile
from src.utils.errors import NotFoundError, ValidationError

DAY_OFF_DEFAULT_DATE = "01-01-1900"
TRAINING_DEFAULT_BACKUP_DATE = "01-01-1901"
ACTIVE_PROFILE_KEY = "active_profile"
DEFAULT_PROFILE = "bulk"


class GoalService:
    """Daily goal management, profile resolution and fallback inheritance."""

    @staticmethod
    def _parse_date(value: str) -> datetime:
        try:
            parsed = datetime.strptime(value, "%d-%m-%Y")
        except (TypeError, ValueError) as exc:
            raise ValidationError(f"invalid date '{value}' (expected DD-MM-YYYY)") from exc
        if parsed.strftime("%d-%m-%Y") != value:
            raise ValidationError(f"invalid date '{value}' (expected DD-MM-YYYY)")
        return parsed

    @staticmethod
    def _validate_profile(profile: str) -> str:
        if profile not in GOAL_PROFILES:
            raise ValidationError(
                f"invalid profile '{profile}' (expected one of {', '.join(GOAL_PROFILES)})"
            )
        return profile

    @staticmethod
    def _to_domain(row) -> DailyGoal:
        return DailyGoal(
            id=row.id,
            date=row.date,
            kcal=row.kcal,
            protein=row.protein,
            carbs=row.carbs,
            fat=row.fat,
            is_default=bool(getattr(row, "is_default", False)),
            is_day_off=bool(getattr(row, "is_day_off", False)),
            is_day_off_default=bool(getattr(row, "is_day_off_default", False)),
            created_at=str(row.created_at) if row.created_at is not None else None,
        )

    @staticmethod
    def _profile_to_domain(row: GoalProfileModel) -> GoalProfile:
        return GoalProfile(
            id=row.id,
            profile=row.profile,
            is_day_off=bool(row.is_day_off),
            kcal=row.kcal,
            protein=row.protein,
            carbs=row.carbs,
            fat=row.fat,
        )

    # --- Active profile -------------------------------------------------

    @staticmethod
    def get_active_profile() -> str:
        row = AppSetting.get_or_none(AppSetting.key == ACTIVE_PROFILE_KEY)
        if row is None or row.value not in GOAL_PROFILES:
            return DEFAULT_PROFILE
        return row.value

    @staticmethod
    def set_active_profile(profile: str) -> str:
        GoalService._validate_profile(profile)
        AppSetting.insert(
            {"key": ACTIVE_PROFILE_KEY, "value": profile}
        ).on_conflict(
            conflict_target=[AppSetting.key], update={"value": profile}
        ).execute()
        return profile

    # --- Goal profiles --------------------------------------------------

    def set_profile_goal(
        self,
        profile: str,
        kcal: float,
        protein: float,
        carbs: float,
        fat: float,
        is_day_off: bool = False,
    ) -> GoalProfile:
        """Create or update the macro goal for a profile (training or day-off)."""
        self._validate_profile(profile)
        with GoalProfileModel._meta.database.atomic():
            row = GoalProfileModel.get_or_none(
                (GoalProfileModel.profile == profile)
                & (GoalProfileModel.is_day_off == bool(is_day_off))
            )
            if row is None:
                row = GoalProfileModel.create(
                    profile=profile,
                    is_day_off=bool(is_day_off),
                    kcal=kcal,
                    protein=protein,
                    carbs=carbs,
                    fat=fat,
                )
            else:
                row.kcal = kcal
                row.protein = protein
                row.carbs = carbs
                row.fat = fat
                row.save()
        return self._profile_to_domain(row)

    def get_profile_goal(self, profile: str, is_day_off: bool = False) -> Optional[GoalProfile]:
        self._validate_profile(profile)
        row = GoalProfileModel.get_or_none(
            (GoalProfileModel.profile == profile)
            & (GoalProfileModel.is_day_off == bool(is_day_off))
        )
        return self._profile_to_domain(row) if row else None

    def get_profiles_state(self) -> dict:
        """Return the full profile configuration plus the active profile."""
        profiles = {name: {"training": None, "day_off": None} for name in GOAL_PROFILES}
        for row in GoalProfileModel.select():
            slot = "day_off" if row.is_day_off else "training"
            if row.profile in profiles:
                profiles[row.profile][slot] = asdict(self._profile_to_domain(row))
        return {"active_profile": self.get_active_profile(), "profiles": profiles}

    # --- Daily goals ----------------------------------------------------

    def _save(
        self,
        goal: DailyGoal,
        is_default: bool,
        is_day_off: bool = False,
        is_day_off_default: bool = False,
    ) -> DailyGoal:
        self._parse_date(goal.date)
        with DailyGoalModel._meta.database.atomic():
            row = DailyGoalModel.get_or_none(DailyGoalModel.date == goal.date)
            values = {
                "kcal": goal.kcal,
                "protein": goal.protein,
                "carbs": goal.carbs,
                "fat": goal.fat,
                "is_default": is_default,
                "is_day_off": is_day_off,
                "is_day_off_default": is_day_off_default,
            }
            if is_default:
                DailyGoalModel.update(is_default=False).where(
                    DailyGoalModel.is_default
                ).execute()
            if is_day_off_default:
                DailyGoalModel.update(is_day_off_default=False).where(
                    DailyGoalModel.is_day_off_default
                ).execute()
            if row is None:
                row = DailyGoalModel.create(date=goal.date, **values)
            else:
                for field, value in values.items():
                    setattr(row, field, value)
                row.save()
        return self._to_domain(row)

    def set_goal(self, goal: DailyGoal) -> DailyGoal:
        """Create or update a single date goal."""
        return self._save(goal, is_default=False, is_day_off=goal.is_day_off)

    def get_goal(self, date: str) -> DailyGoal:
        """Get goal for a given date.

        Fallback chain: explicit date -> closest past dated goal ->
        active profile training default -> legacy global default.
        """
        target = self._parse_date(date)
        row = DailyGoalModel.get_or_none(
            (DailyGoalModel.date == date) & (~DailyGoalModel.is_day_off_default)
        )
        if row is None:
            dated_goals = [
                candidate
                for candidate in DailyGoalModel.select().where(
                    (~DailyGoalModel.is_default)
                    & (~DailyGoalModel.is_day_off_default)
                    & (~DailyGoalModel.is_day_off)
                )
                if self._parse_date(candidate.date) < target
            ]
            if dated_goals:
                row = max(dated_goals, key=lambda candidate: self._parse_date(candidate.date))
        if row is None:
            profile_goal = self.get_profile_goal(self.get_active_profile(), is_day_off=False)
            if profile_goal is not None:
                return DailyGoal(
                    date=date,
                    kcal=profile_goal.kcal,
                    protein=profile_goal.protein,
                    carbs=profile_goal.carbs,
                    fat=profile_goal.fat,
                    is_day_off=False,
                )
            row = DailyGoalModel.get_or_none(DailyGoalModel.is_default)
        if row is None:
            raise NotFoundError(f"no goal found for '{date}'")
        return self._to_domain(row)

    def set_default(self, goal: DailyGoal) -> DailyGoal:
        """Set or update the global default (training day) goal (legacy)."""
        return self._save(goal, is_default=True)

    def set_day_off_default(self, goal: DailyGoal) -> DailyGoal:
        """Set or update the global Day Off default goal (legacy)."""
        target_goal = DailyGoal(
            date=DAY_OFF_DEFAULT_DATE,
            kcal=goal.kcal,
            protein=goal.protein,
            carbs=goal.carbs,
            fat=goal.fat,
            is_default=False,
            is_day_off=True,
            is_day_off_default=True,
        )
        return self._save(
            target_goal,
            is_default=False,
            is_day_off=True,
            is_day_off_default=True,
        )

    def _day_off_source(self):
        """Resolve the Day Off macro source: active profile first, legacy default as fallback."""
        profile_goal = self.get_profile_goal(self.get_active_profile(), is_day_off=True)
        if profile_goal is not None:
            return profile_goal.kcal, profile_goal.protein, profile_goal.carbs, profile_goal.fat
        off_row = DailyGoalModel.get_or_none(DailyGoalModel.is_day_off_default)
        if off_row is not None:
            return off_row.kcal, off_row.protein, off_row.carbs, off_row.fat
        return None

    def get_goal_profiles(self) -> dict:
        """Return profile state plus legacy global defaults (backward compatible)."""
        tr_row = DailyGoalModel.get_or_none(DailyGoalModel.is_default)
        off_row = DailyGoalModel.get_or_none(DailyGoalModel.is_day_off_default)
        state = self.get_profiles_state()
        return {
            "training_default": asdict(self._to_domain(tr_row)) if tr_row else None,
            "day_off_default": asdict(self._to_domain(off_row)) if off_row else None,
            "active_profile": state["active_profile"],
            "profiles": state["profiles"],
        }

    def toggle_day_off(self, date: str, is_day_off: Optional[bool] = None) -> DailyGoal:
        """Enable, disable, or flip Day Off mode for a specific date."""
        self._parse_date(date)
        if is_day_off is None:
            try:
                current = self.get_goal(date)
                target_state = not current.is_day_off
            except NotFoundError:
                target_state = True
        else:
            target_state = bool(is_day_off)

        with DailyGoalModel._meta.database.atomic():
            if target_state:
                macros = self._day_off_source()
                if macros is None:
                    raise NotFoundError(
                        "no day-off goal configured; set a day-off goal for the active profile first"
                    )
                kcal, protein, carbs, fat = macros
                existing = DailyGoalModel.get_or_none(DailyGoalModel.date == date)
                if existing is not None and existing.is_default:
                    # Preserve the training default on a safe sentinel date before overriding this date
                    backup = DailyGoalModel.get_or_none(
                        DailyGoalModel.date == TRAINING_DEFAULT_BACKUP_DATE
                    )
                    if backup is None:
                        DailyGoalModel.create(
                            date=TRAINING_DEFAULT_BACKUP_DATE,
                            kcal=existing.kcal,
                            protein=existing.protein,
                            carbs=existing.carbs,
                            fat=existing.fat,
                            is_default=True,
                            is_day_off=False,
                            is_day_off_default=False,
                        )
                    else:
                        backup.kcal = existing.kcal
                        backup.protein = existing.protein
                        backup.carbs = existing.carbs
                        backup.fat = existing.fat
                        backup.is_default = True
                        backup.save()
                    existing.is_default = False
                    existing.save()

                return self._save(
                    DailyGoal(
                        date=date,
                        kcal=kcal,
                        protein=protein,
                        carbs=carbs,
                        fat=fat,
                        is_day_off=True,
                    ),
                    is_default=False,
                    is_day_off=True,
                    is_day_off_default=False,
                )

            # Disabling Day Off: remove date-specific day-off override so normal goal chain applies
            existing = DailyGoalModel.get_or_none(DailyGoalModel.date == date)
            if existing is not None and existing.is_day_off and not existing.is_day_off_default:
                existing.delete_instance()

        return self.get_goal(date)
