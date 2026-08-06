from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def is_valid_mission(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        hranked_crew: list[CrewMember] = [
            m for m in self.crew
            if m.rank == Rank.COMMANDER or m.rank == Rank.CAPTAIN
        ]
        if len(hranked_crew) == 0:
            raise ValueError("Must have at least one Commander or Captain")
        exp_crew: list[CrewMember] = [m for m in self.crew
                                      if m.years_experience >= 5]
        if self.duration_days > 365:
            if len(exp_crew) < len(self.crew)/2:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")
        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 40)
    crew_memb: list[CrewMember] = [
                CrewMember(
                    member_id="C001",
                    name="Sarah Connor",
                    specialization="Mission Command",
                    rank=Rank.COMMANDER,
                    years_experience=10,
                    age=35
                ),
                CrewMember(
                    member_id="C002",
                    name="John Smith",
                    specialization="Navigation",
                    rank=Rank.LIEUTENANT,
                    years_experience=10,
                    age=28
                ),
                CrewMember(
                    member_id="C003",
                    name="Alice Johnson",
                    specialization="Engineering",
                    rank=Rank.OFFICER,
                    years_experience=3,
                    age=30
                )
    ]
    try:
        mission_0 = SpaceMission(
            mission_name="Mars Colony Establishment",
            mission_id="M2024_MARS",
            destination="Mars",
            duration_days=900,
            budget_millions=2500.0,
            launch_date=datetime.fromisoformat("2026-12-12"),
            crew=crew_memb
        )

        print("Valid mission created:")
        print(f"Mission: {mission_0.mission_name}")
        print(f"ID: {mission_0.mission_id}")
        print(f"Destination: {mission_0.destination}")
        print(f"Duration: {mission_0.duration_days} days")
        print(f"Budget: ${mission_0.budget_millions}M")
        print(f"Crew size: {len(mission_0.crew)}")
        print("Crew members:")
        for member in mission_0.crew:
            print(f"- {member.name} ({member.rank.value}) "
                  f"- {member.specialization}")

    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("=" * 40)

    print("Expected validation error:")
    try:
        SpaceMission(
            mission_name="Fail Mission",
            mission_id="M0015",
            destination="Moon",
            duration_days=10,
            budget_millions=100.0,
            launch_date=datetime.fromisoformat("2026-12-12"),
            crew=[
                CrewMember(
                    name="Noob Terminator",
                    specialization="Cook",
                    rank=Rank.CADET,
                    years_experience=0,
                    member_id="NOOB00",
                    age=20
                )
            ]
        )
    except ValidationError as e:
        for error in e.errors():
            print(error['msg'])


if __name__ == "__main__":
    main()
