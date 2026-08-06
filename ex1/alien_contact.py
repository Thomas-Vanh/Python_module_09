from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate_contact(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at "
                             "least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    print("="*40)
    print("Valid contact report:")
    contact_0: AlienContact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.fromisoformat("2004-03-24"),
        signal_strength=8.5,
        location="Area 51, Nevada",
        duration_minutes=45,
        witness_count=5,
        contact_type=ContactType.RADIO,
        message_received="Greetings from Zeta Reticuli"
    )
    print(f"ID: {contact_0.contact_id}")
    print(f"Type: {contact_0.contact_type}")
    print(f"Location: {contact_0.location}")
    print(f"Signal: {contact_0.signal_strength}")
    print(f"Duration: {contact_0.duration_minutes}")
    print(f"Witnesses: {contact_0.witness_count}")
    print(f"Message: '{contact_0.message_received}'\n")
    print("="*40)
    print("Expected validation error:")
    try:
        contact_1: AlienContact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.fromisoformat("2004-03-24"),
            signal_strength=8.5,
            location="Area 51, Nevada",
            duration_minutes=45,
            witness_count=2,
            contact_type=ContactType.TELEPATHIC,
            message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])
