"""
Helper utility functions
"""

from datetime import datetime, timedelta
from config.settings import DATE_FORMAT, TIME_FORMAT, DATETIME_FORMAT
import random


class Helpers:
    """Helper functions class"""
    
    @staticmethod
    def format_datetime(dt_string):
        """Format datetime string for display"""
        try:
            dt = datetime.strptime(dt_string, DATETIME_FORMAT)
            return dt.strftime("%B %d, %Y at %I:%M %p")
        except:
            return dt_string
    
    @staticmethod
    def parse_datetime(date_str, time_str):
        """Parse date and time strings into datetime object"""
        try:
            dt_string = f"{date_str} {time_str}:00"
            return datetime.strptime(dt_string, DATETIME_FORMAT)
        except ValueError as e:
            raise ValueError(f"Invalid date/time format: {e}")
    
    @staticmethod
    def calculate_charge(distance):
        """Calculate ride charge based on distance"""
        # Base fare: $5
        # Per km: $2
        base_fare = 5.0
        per_km = 2.0
        return round(base_fare + (distance * per_km), 2)
    
    @staticmethod
    def estimate_duration(distance):
        """Estimate ride duration in minutes based on distance"""
        # Assume average speed of 40 km/h
        avg_speed = 40
        duration_hours = distance / avg_speed
        duration_minutes = int(duration_hours * 60)
        return duration_minutes
    
    @staticmethod
    def generate_random_distance():
        """Generate random distance for demo purposes"""
        return round(random.uniform(5.0, 50.0), 2)
    
    @staticmethod
    def clear_screen():
        """Clear console screen"""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def press_enter_to_continue():
        """Wait for user to press enter"""
        input("\nPress Enter to continue...")
    
    @staticmethod
    def print_header(title):
        """Print formatted header"""
        print("\n" + "=" * 60)
        print(f"  {title}")
        print("=" * 60)
    
    @staticmethod
    def print_section(title):
        """Print formatted section"""
        print(f"\n--- {title} ---")
    
    @staticmethod
    def format_table_row(columns, widths):
        """Format a table row with specified column widths"""
        row = ""
        for col, width in zip(columns, widths):
            row += str(col).ljust(width)
        return row
    
    @staticmethod
    def check_booking_overlap(booking1_datetime, booking1_duration, 
                             booking2_datetime, booking2_duration):
        """
        Check if two bookings overlap
        Returns True if there is overlap
        """
        # Parse datetime strings if needed
        if isinstance(booking1_datetime, str):
            booking1_datetime = datetime.strptime(booking1_datetime, DATETIME_FORMAT)
        if isinstance(booking2_datetime, str):
            booking2_datetime = datetime.strptime(booking2_datetime, DATETIME_FORMAT)
        
        # Calculate end times
        booking1_end = booking1_datetime + timedelta(minutes=booking1_duration)
        booking2_end = booking2_datetime + timedelta(minutes=booking2_duration)
        
        # Check for overlap
        if booking1_datetime < booking2_end and booking2_datetime < booking1_end:
            return True
        return False