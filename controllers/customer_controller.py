"""
Customer Controller
Handles customer-related operations
"""

from database.db_manager import get_db
from models.booking import Booking
from utils.helpers import Helpers
from datetime import datetime


class CustomerController:
    """Controller for customer operations"""
    
    def __init__(self):
        self.db = get_db()
        self.helpers = Helpers()
    
    def create_booking(self, customer_id, booking_data):
        """Create a new booking"""
        try:
            # Parse datetime
            booking_datetime = self.helpers.parse_datetime(
                booking_data['date'],
                booking_data['time']
            )
            
            # Generate distance and calculate charge
            distance = self.helpers.generate_random_distance()
            charge = self.helpers.calculate_charge(distance)
            duration = self.helpers.estimate_duration(distance)
            
            # Insert booking
            query = """
                INSERT INTO booking (customer_id, pick_up_location, drop_location, 
                                   date_and_time, charge, distance, duration, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
            """
            booking_id = self.db.execute_query(query, (
                customer_id,
                booking_data['pickup'],
                booking_data['dropoff'],
                booking_datetime.strftime('%Y-%m-%d %H:%M:%S'),
                charge,
                distance,
                duration
            ))
            
            # Create corresponding trip
            self._create_trip(booking_id)
            
            return True, f"Booking created successfully! Booking ID: {booking_id}, Estimated Charge: ${charge}"
        
        except Exception as e:
            return False, f"Booking failed: {str(e)}"
    
    def _create_trip(self, booking_id):
        """Create trip entry for booking"""
        query = """
            INSERT INTO trip (booking_id, trip_status)
            VALUES (?, 'scheduled')
        """
        self.db.execute_query(query, (booking_id,))
    
    def get_customer_bookings(self, customer_id):
        """Get all bookings for a customer"""
        query = """
            SELECT b.*, d.name as driver_name, d.phone as driver_phone
            FROM booking b
            LEFT JOIN driver d ON b.driver_id = d.driver_id
            WHERE b.customer_id = ?
            ORDER BY b.date_and_time DESC
        """
        results = self.db.execute_query(query, (customer_id,), fetch_all=True)
        return results if results else []
    
    def get_booking_by_id(self, booking_id, customer_id):
        """Get specific booking details"""
        query = """
            SELECT b.*, d.name as driver_name, d.phone as driver_phone,
                   v.vehicle_type, v.vehicle_num, v.model
            FROM booking b
            LEFT JOIN driver d ON b.driver_id = d.driver_id
            LEFT JOIN vehicle v ON d.driver_id = v.driver_id
            WHERE b.booking_id = ? AND b.customer_id = ?
        """
        result = self.db.execute_query(query, (booking_id, customer_id), fetch_one=True)
        return result
    
    def update_booking(self, booking_id, customer_id, update_data):
        """Update booking details"""
        try:
            # Check if booking exists and belongs to customer
            booking = self.get_booking_by_id(booking_id, customer_id)
            if not booking:
                return False, "Booking not found"
            
            # Check if booking can be updated (not completed or cancelled)
            if booking['status'] in ['completed', 'cancelled']:
                return False, f"Cannot update {booking['status']} booking"
            
            # Parse new datetime
            booking_datetime = self.helpers.parse_datetime(
                update_data['date'],
                update_data['time']
            )
            
            # Recalculate charge if needed
            distance = self.helpers.generate_random_distance()
            charge = self.helpers.calculate_charge(distance)
            duration = self.helpers.estimate_duration(distance)
            
            # Update booking
            query = """
                UPDATE booking
                SET pick_up_location = ?, drop_location = ?, date_and_time = ?,
                    charge = ?, distance = ?, duration = ?
                WHERE booking_id = ? AND customer_id = ?
            """
            self.db.execute_query(query, (
                update_data['pickup'],
                update_data['dropoff'],
                booking_datetime.strftime('%Y-%m-%d %H:%M:%S'),
                charge,
                distance,
                duration,
                booking_id,
                customer_id
            ))
            
            return True, "Booking updated successfully"
        
        except Exception as e:
            return False, f"Update failed: {str(e)}"
    
    def cancel_booking(self, booking_id, customer_id):
        """Cancel a booking"""
        try:
            # Check if booking exists
            booking = self.get_booking_by_id(booking_id, customer_id)
            if not booking:
                return False, "Booking not found"
            
            # Check if already cancelled
            if booking['status'] == 'cancelled':
                return False, "Booking is already cancelled"
            
            # Check if completed
            if booking['status'] == 'completed':
                return False, "Cannot cancel completed booking"
            
            # Update booking status
            query = "UPDATE booking SET status = 'cancelled' WHERE booking_id = ?"
            self.db.execute_query(query, (booking_id,))
            
            # Update trip status
            query = "UPDATE trip SET trip_status = 'cancelled' WHERE booking_id = ?"
            self.db.execute_query(query, (booking_id,))
            
            return True, "Booking cancelled successfully"
        
        except Exception as e:
            return False, f"Cancellation failed: {str(e)}"