"""Check whether two classroom bookings conflict on the same day."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    room: str
    start: int  # minutes since midnight
    end: int

    def __post_init__(self):
        if not self.room.strip() or not 0 <= self.start < self.end <= 1440:
            raise ValueError("Specify a room and a non-empty interval within one day")

    def conflicts_with(self, other):
        return (self.room == other.room
                and self.start < other.end
                and other.start < self.end)
