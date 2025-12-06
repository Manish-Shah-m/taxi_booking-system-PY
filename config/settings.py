"""
Configuration settings for the Taxi Booking System
"""

import os

# Database Configuration
DATABASE_NAME = 'taxi_booking.db'
DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), DATABASE_NAME)

# Application Settings
APP_NAME = "Taxi Booking System"
APP_VERSION = "1.0.0"

# Default Admin Credentials (for initial setup)
DEFAULT_ADMIN = {
    'username': 'admin',
    'password': 'admin123',
    'name': 'System Administrator',
    'phone': '0000000000'
}

# Default Drivers (for testing)
DEFAULT_DRIVERS = [
    {
        'username': 'driver1',
        'password': 'driver123',
        'name': 'James Wilson',
        'address': '456 Oak Ave',
        'phone': '1111111111',
        'email': 'driver1@taxi.com',
        'license_num': 'DL001',
        'status': 'available'
    },
    {
        'username': 'driver2',
        'password': 'driver123',
        'name': 'Sarah Johnson',
        'address': '789 Pine St',
        'phone': '2222222222',
        'email': 'driver2@taxi.com',
        'license_num': 'DL002',
        'status': 'available'
    },
    {
        'username': 'driver3',
        'password': 'driver123',
        'name': 'Michael Brown',
        'address': '321 Elm St',
        'phone': '3333333333',
        'email': 'driver3@taxi.com',
        'license_num': 'DL003',
        'status': 'available'
    }
]

# Default Vehicles
DEFAULT_VEHICLES = [
    {
        'vehicle_type': 'Sedan',
        'vehicle_num': 'ABC123',
        'capacity': 4,
        'model': 'Toyota Camry 2022'
    },
    {
        'vehicle_type': 'SUV',
        'vehicle_num': 'XYZ789',
        'capacity': 6,
        'model': 'Honda CR-V 2023'
    },
    {
        'vehicle_type': 'Sedan',
        'vehicle_num': 'DEF456',
        'capacity': 4,
        'model': 'Hyundai Elantra 2022'
    }
]

# Booking Status Options
BOOKING_STATUS = ['pending', 'confirmed', 'completed', 'cancelled']

# Driver Status Options
DRIVER_STATUS = ['available', 'busy', 'offline']

# Payment Methods
PAYMENT_METHODS = ['cash', 'card', 'online']

# Payment Status
PAYMENT_STATUS_OPTIONS = ['pending', 'completed', 'failed', 'refunded']

# Trip Status
TRIP_STATUS_OPTIONS = ['scheduled', 'in_progress', 'completed', 'cancelled']

# Date and Time Formats
DATE_FORMAT = '%Y-%m-%d'
TIME_FORMAT = '%H:%M'
DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'

# Validation Rules
MIN_PASSWORD_LENGTH = 6
PHONE_LENGTH = 10