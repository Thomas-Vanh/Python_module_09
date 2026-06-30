from __future__ import annotations
from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime


class ContactType(str, Enum):  # Class heritate str and enum so pydantic know..
    RADIO = "radio"            # ..that data given corespond to one of this str
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):  # Our data class
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)  # ge: greater than or equal
    witness_count: int = Field(ge=1, le=100)  # le: less than or equal
    message_received: str | None = Field(max_length=500, default=None)
    is_verified: bool = Field(default=False)

# Decorator method - validate entire model after all fields have been validated
    @model_validator(mode='after')
    def validate(self) -> 'AlienContact':  # Has access to self
        if not self.contact_id.startswith("AC"):  # Our mixed conditions
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type == "telepathic" and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at "
                             "least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self  # Return self so pydantic knows that all is good
# raise ValueError catch by pydantic and store it in ValidationError


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    print("="*40)
    print("Valid contact report:")
    contact_0: AlienContact = AlienContact(
        contact_id="AC_2024_001",
        timestamp="2004-03-24",
        signal_strength=8.5,
        location="Area 51, Nevada",
        duration_minutes=45,
        witness_count=5,
        contact_type="radio",
        message_received="Greetings from Zeta Reticuli"
    )
    print(f"ID: {contact_0.contact_id}")
    print(f"Type: {contact_0.contact_type}")
    print(f"Location: {contact_0.location}")
    print(f"Signal: {contact_0.signal_strength}")
    print(f"Duration: {contact_0.duration_minutes}")
    print(f"Witnesses: {contact_0.witness_count}")
    print(f"Message: {contact_0.message_received}\n")
    print("="*40)
    print("Expected validation error:")
    try:
        contact_1: AlienContact = AlienContact(
            contact_id="AC_2024_001",
            timestamp="2004-03-24",
            signal_strength=8.5,
            location="Area 51, Nevada",
            duration_minutes=45,
            witness_count=3,
            contact_type="telepathic",
            message_received="Greetings from Zeta Reticuli"
        )
    except ValidationError as e:
        for error in e.errors():
            # 'msg' iterate e.error() to have only the message
            print(error['msg'].strip("Value error,"))  # Strip the name error
