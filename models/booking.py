"""
Booking Model
Represents a taxi booking in the system
"""

from datetime import datetime


class Booking:
    """Booking class"""
    
    def __init__(self, booking_id=None, customer_id=None, driver_id=None,
                 admin_id=None, pick_up_location=None, drop_location=None,
                 date_and_time=None, charge=0.0, distance=0.0,
                 status='pending', duration=0, created_at=None):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.driver_id = driver_id
        self.admin_id = admin_id
        self.pick_up_location = pick_up_location
        self.drop_location = drop_location
        self.date_and_time = date_and_time
        self.charge = charge
        self.distance = distance
        self.status = status
        self.duration = duration
        self.created_at = created_at or datetime.now()
    
    def to_dict(self):
        """Convert booking object to dictionary"""
        return {
            'booking_id': self.booking_id,
            'customer_id': self.customer_id,
            'driver_id': self.driver_id,
            'admin_id': self.admin_id,
            'pick_up_location': self.pick_up_location,
            'drop_location': self.drop_location,
            'date_and_time': self.date_and_time,
            'charge': self.charge,
            'distance': self.distance,
            'status': self.status,
            'duration': self.duration,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        """Create Booking object from dictionary"""
        return Booking(
            booking_id=data.get('booking_id'),
            customer_id=data.get('customer_id'),
            driver_id=data.get('driver_id'),
            admin_id=data.get('admin_id'),
            pick_up_location=data.get('pick_up_location'),
            drop_location=data.get('drop_location'),
            date_and_time=data.get('date_and_time'),
            charge=data.get('charge', 0.0),
            distance=data.get('distance', 0.0),
            status=data.get('status', 'pending'),
            duration=data.get('duration', 0),
            created_at=data.get('created_at')
        )
    
    def __str__(self):
        return f"Booking #{self.booking_id}: {self.pick_up_location} → {self.drop_location} ({self.status})"