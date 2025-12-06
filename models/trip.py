"""
Trip Model
Represents a trip/ride
"""

from datetime import datetime


class Trip:
    """Trip class"""
    
    def __init__(self, trip_id=None, booking_id=None, trip_start=None,
                 trip_end=None, distance=0.0, trip_status='scheduled'):
        self.trip_id = trip_id
        self.booking_id = booking_id
        self.trip_start = trip_start
        self.trip_end = trip_end
        self.distance = distance
        self.trip_status = trip_status
    
    def to_dict(self):
        """Convert trip object to dictionary"""
        return {
            'trip_id': self.trip_id,
            'booking_id': self.booking_id,
            'trip_start': self.trip_start,
            'trip_end': self.trip_end,
            'distance': self.distance,
            'trip_status': self.trip_status
        }
    
    @staticmethod
    def from_dict(data):
        """Create Trip object from dictionary"""
        return Trip(
            trip_id=data.get('trip_id'),
            booking_id=data.get('booking_id'),
            trip_start=data.get('trip_start'),
            trip_end=data.get('trip_end'),
            distance=data.get('distance', 0.0),
            trip_status=data.get('trip_status', 'scheduled')
        )
    
    def __str__(self):
        return f"Trip #{self.trip_id} - Booking #{self.booking_id} ({self.trip_status})"