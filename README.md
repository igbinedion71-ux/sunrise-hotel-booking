# Sunrise Hotel - Room Booking System

A Python desktop GUI application for Sunrise Hotel reception staff to manage room availability, bookings, cancellation, and multi-currency billing.

## Features 
- View available rooms (number, type, price per night, availability status)
- Book a room with guest details, input validation, and JSON persistence
- View all current bookings and statuses
- Multi-currency bill conversion via ExchangeRate-API

## Project files
- 'main.py' - GUI interface and API integration
- 'hotel.py' - 00P classes ('Room', 'Booking', 'HotelSystem')
- 'hotel_data.json - Local JSON storage for rooms and bookings
- 'test_hotel.py' - Automated unit tests using 'unittest'

## How to Run
- Install dependencies: 'pip install  requests customtkinter'
- Run application: 'python3 main.py'
- Run unit tests: 'python3 -m unittest
