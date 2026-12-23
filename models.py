from abc import ABC, abstractmethod


class Room(ABC):
    """Abstract room class."""

    def __init__(self, room_number: str, price_per_day: float):
        self.room_number = room_number
        self.price_per_day = price_per_day
        self.is_available = True

    @abstractmethod
    def get_room_type(self) -> str:
        """Return the room type."""
        pass

    @abstractmethod
    def calculate_price(self, days: int) -> float:
        """Calculate the total price."""
        pass

    def book(self) -> None:
        self.is_available = False

    def release(self) -> None:
        self.is_available = True

    def to_dict(self) -> dict:
        return {
            "room_number": self.room_number,
            "price_per_day": self.price_per_day,
            "is_available": self.is_available,
            "room_type": self.get_room_type(),
        }


class StandardRoom(Room):
    def get_room_type(self) -> str:
        return "Standard Room"

    def calculate_price(self, days: int) -> float:
        return self.price_per_day * days


class DeluxeRoom(Room):
    def get_room_type(self) -> str:
        return "Deluxe Room"

    def calculate_price(self, days: int) -> float:
        # Deluxe room includes breakfast
        return self.price_per_day * days + 20


class SuiteRoom(Room):
    def get_room_type(self) -> str:
        return "Suite"

    def calculate_price(self, days: int) -> float:
        # Suite includes breakfast and free parking
        return self.price_per_day * days + 50