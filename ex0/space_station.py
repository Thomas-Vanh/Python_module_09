from datetime import datetime
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200, default=None)


def main() -> None:
    var: SpaceStation = SpaceStation(
        station_id="DS-1",
        name="Death Star",
        crew_size=20,
        power_level=99.8,
        oxygen_level=99.9,
        last_maintenance=datetime.fromisoformat("2556-03-24T19:30:00")
        )
    print("Space Station Data Validation")
    print("=" * 40)
    print("Valid station created:")
    print(f"ID: {var.station_id}")
    print(f"Name: {var.name}")
    print(f"Crew: {var.crew_size} people")
    print(f"Power: {var.power_level}%")
    print(f"Oxygen: {var.oxygen_level}%")
    if var.is_operational:
        print("Status: Operational\n")
    else:
        print("Status: Not Operational\n")
    print("=" * 40)
    print("Expected validation error:")
    try:
        var_1: SpaceStation = SpaceStation(
            station_id="DS-2",
            name="Death Star",
            crew_size=25,
            power_level=10.8,
            oxygen_level=-15.9,
            last_maintenance=datetime.fromisoformat("2556-03-24T19:30:00")
        )
        print(f"ID: {var_1.station_id}")
    except ValidationError as e:
        for error in e.errors():
            print(error['msg'])


if __name__ == "__main__":
    main()
