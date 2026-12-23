from models import StandardRoom, DeluxeRoom, SuiteRoom
from storage import Storage


class HotelManager:
    def __init__(self, storage: Storage):
        self.rooms = []
        self.storage = storage

    def add_room(self, room) -> None:
        self.rooms.append(room)
        print(f"Room {room.room_number} added.")

    def find_room(self, room_number: str):
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    def book_room(self, room_number: str, days: int) -> None:
        room = self.find_room(room_number)

        if room is None:
            print("Room not found.")
        elif not room.is_available:
            print("This room is already booked.")
        else:
            room.book()
            total = room.calculate_price(days)
            print(
                f"Room {room_number} booked for {days} days. "
                f"Total price: ${total:.2f}"
            )

    def release_room(self, room_number: str) -> None:
        room = self.find_room(room_number)

        if room is None:
            print("Room not found.")
        else:
            room.release()
            print(f"Room {room_number} is available again.")

    def show_rooms(self) -> None:
        if not self.rooms:
            print("No rooms in the system.")
            return

        for room in self.rooms:
            status = "Available" if room.is_available else "Booked"
            print(
                f"Room: {room.room_number} | "
                f"Type: {room.get_room_type()} | "
                f"Price: ${room.price_per_day:.2f} | "
                f"Status: {status}"
            )

    def save_data(self) -> None:
        data = [room.to_dict() for room in self.rooms]
        self.storage.save(data)

    def load_data(self) -> None:
        saved_data = self.storage.load()

        for item in saved_data:
            room_type = item.get("room_type")
            room_number = item["room_number"]
            price = item["price_per_day"]

            if room_type == "Standard Room":
                room = StandardRoom(room_number, price)
            elif room_type == "Deluxe Room":
                room = DeluxeRoom(room_number, price)
            elif room_type == "Suite":
                room = SuiteRoom(room_number, price)
            else:
                continue

            room.is_available = item["is_available"]
            self.rooms.append(room)

        print("Saved data loaded.")