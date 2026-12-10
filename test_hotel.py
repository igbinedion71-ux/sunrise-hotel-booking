import unittest
import os
from hotel import HotelManager

class TestHotelSystem(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_hotel_data.json"
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        self.hotel = HotelManager(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_initial_rooms(self):
        self.assertEqual(len(self.hotel.get_available_rooms()), 5)

    def test_booking_and_cancellation(self):
        booking = self.hotel.book_room(101, "Alice Smith", "07700900011", "2026-12-20", 2)
        self.assertEqual(len(self.hotel.get_available_rooms()), 4)

        self.hotel.cancel_booking(booking.booking_id)
        self.assertEqual(len(self.hotel.get_available_rooms()), 5)

if __name__ == "__main__":
    unittest.main()