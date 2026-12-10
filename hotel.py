import json
import os
from datetime import datetime

class Room:
    def __init__(self, room_number, room_type, price_per_night, is_available=True):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_available = is_available

    def get_status(self):
        return "Available" if self.is_available else "Booked"

    def to_dict(self):
        return {
            "room_number": self.room_number,
            "room_type": self.room_type,
            "price_per_night": self.price_per_night,
            "is_available": self.is_available
        }

class Booking:
    def __init__(self, booking_id, guest_name, contact, room_number, room_type, check_in, nights, total_cost, status="Active"):
        self.booking_id = booking_id
        self.guest_name = guest_name
        self.contact = contact
        self.room_number = room_number
        self.room_type = room_type
        self.check_in = check_in
        self.nights = nights
        self.total_cost = total_cost
        self.status = status

    def to_dict(self):
        return self.__dict__

class HotelManager:
    def __init__(self, filename="hotel_data.json"):
        self.filename = filename
        self.rooms = []
        self.bookings = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.rooms = [Room(**r) for r in data.get("rooms", [])]
                self.bookings = [Booking(**b) for b in data.get("bookings", [])]

        else:
            self.rooms = [
                Room(101, "Single", 65.00),
                Room(102, "Double", 90.00),
                Room(103, "Suite", 150.00),
                Room(104, "Single", 65.00),
                Room(105, "Double", 90.00)
            ]
            self.save_data()

    def save_data(self):
        data = {
            "rooms": [r.to_dict() for r in self.rooms],
            "bookings": [b.to_dict() for b in self.bookings]
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def get_available_rooms(self):
        return [r for r in self.rooms if r.is_available]

    def book_room(self, room_number, guest_name, contact, check_in, nights):
        if not guest_name.strip() or not contact.strip():
            raise ValueError("Guest name and contact number are required.")
        if nights <= 0:
            raise ValueError("Nights must be at least 1.")
        datetime.strptime(check_in, "%Y-%m-%d")

        room = next((r for r in self.rooms if r.room_number == room_number), None)
        if not room or not room.is_available:
            raise ValueError("Room is not available.")

        room.is_available = False
        total_cost = round(room.price_per_night * nights, 2)
        booking_id = f"BK-{len(self.bookings) + 101}"

        new_booking = Booking(
            booking_id, guest_name.strip(), contact.strip(),
            room.room_number, room.room_type, check_in, nights, total_cost
        )
        self.bookings.append(new_booking)
        self.save_data()
        return new_booking

    def cancel_booking(self, booking_id):
        booking = next((b for b in self.bookings if b.booking_id == booking_id and b.status == "Active"), None)
        if not booking:
            raise ValueError("Active booking not found.")

        booking.status = "Cancelled"
        room = next((r for r in self.rooms if r.room_number == booking.room_number), None)
        if room:
            room.is_available = True

        self.save_data()
        return True
    

            
                                 
                                 
    
        

    
    