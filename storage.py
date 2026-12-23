import json
from abc import ABC, abstractmethod


class Storage(ABC):
    """Abstract storage interface."""

    @abstractmethod
    def save(self, data: list) -> None:
        pass

    @abstractmethod
    def load(self) -> list:
        pass


class JsonStorage(Storage):
    """JSON file storage implementation."""

    def __init__(self, file_name: str = "rooms.json"):
        self.file_name = file_name

    def save(self, data: list) -> None:
        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        print("Data saved to rooms.json")

    def load(self) -> list:
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            print("No saved data found. A new file will be created.")
            return []