from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Contact:
    id: str
    satellite: str
    station: str
    start: int
    end: int
    value: int
    
    def __post_init__(self) -> None:
        if self.start >= self.end:
            raise ValueError("Contact end must be after its start.")
    
    @property
    def duration(self) -> int:
        return self.end - self.start
    
    def overlaps(self, other: Contact) -> bool:
        return self.start < other.end and other.start < self.end
    
    def shared_satellite(self, other: Contact) -> bool:
        return self.satellite == other.satellite
    
    def shared_station(self, other: Contact) -> bool:
        return self.station == other.station
    
    def conflicts(self, other: Contact) -> bool:
        # Intervals are half open [start, end)
        return (self.shared_satellite(other) or self.shared_station(other)) and self.overlaps(other)