from models import StandardRoom, DeluxeRoom, SuiteRoom
from storage import JsonStorage
from manager import HotelManager


def main():
    storage = JsonStorage()
    manager = HotelManager(storage)

    # Add sample rooms
    manager.add_room(StandardRoom("101", 100))
    manager.add_room(DeluxeRoom("201", 180))
    manager.add_room(SuiteRoom("301", 300))

    while True:
        print("\n===== Hotel Management System =====")
        print("1. Show all rooms")
        print("2. Book a room")
        print("3. Release a room")
        print("4. Save data")
        print("5. Load data")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.show_rooms()

        elif choice == "2":
            number = input("Enter room number: ")
            days = int(input("Enter number of days: "))
            manager.book_room(number, days)

        elif choice == "3":
            number = input("Enter room number: ")
            manager.release_room(number)

        elif choice == "4":
            manager.save_data()

        elif choice == "5":
            manager.load_data()

        elif choice == "6":
            manager.save_data()
            print("Data saved. Goodbye.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()