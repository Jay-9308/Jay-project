# Hotel Management System

## Overview
This is a Python-based hotel management system. It supports different room types, room booking, room release, price calculation, and JSON data storage.

## Design
- `Room`: abstract base class
- `StandardRoom`, `DeluxeRoom`, `SuiteRoom`: concrete classes
- `Storage`: abstract interface
- `JsonStorage`: JSON implementation
- `HotelManager`: manages rooms and business operations

## Features
- Add different types of rooms
- Show room information
- Book a room
- Release a room
- Calculate total price
- Save and load data using JSON
- English interface and documentation

## How to Run
1. Put all Python files in the same folder.
2. Run `main.py`.
3. Use the menu to manage rooms.
4. The data will be saved in `rooms.json`.