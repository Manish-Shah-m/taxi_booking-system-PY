"""
Admin Controller
Handles administrator operations
"""

from database.db_manager import get_db
from utils.helpers import Helpers
from datetime import datetime


class AdminController:
    """Controller for admin operations"""
    
    def __init__(self):
        self.db = get_db()
        self.helpers = Helpers()
    
    def get_all_bookings(self, status_filter=None):
        """Get all bookings in the system"""
        if status_filter:
            query = """
                SELECT b.*, c.name as customer_name, c.phone as customer_phone,
                       d.name as driver_name, d.phone as driver_phone
                FROM booking b
                JOIN customer c ON b.customer_id = c.customer_id
                LEFT JOIN driver d ON b.driver_id = d.driver_id
                WHERE b.status = ?
                ORDER BY b.date_and_time DESC
            """
            results = self.db.execute_query(query, (status_filter,), fetch_all=True)
        else:
            query = """
                SELECT b.*, c.name as customer_name, c.phone as customer_phone,
                       d.name as driver_name, d.phone as driver_phone
                FROM booking b
                JOIN customer c ON b.customer_id = c.customer_id
                LEFT JOIN driver d ON b.driver_id = d.driver_id
                ORDER BY b.date_and_time DESC
            """
            results = self.db.execute_query(query, fetch_all=True)
        
        return results if results else []
    
    def get_available_drivers(self, booking_datetime, duration):
        """Get drivers available for a specific time slot"""
        query = """
            SELECT d.*, v.vehicle_type, v.vehicle_num, v.model
            FROM driver d
            LEFT JOIN vehicle v ON d.driver_id = v.driver_id
            WHERE d.status = 'available'
        """
        all_drivers = self.db.execute_query(query, fetch_all=True)
        
        if not all_drivers:
            return []
        
        # Filter out drivers with conflicting bookings
        available_drivers = []
        for driver in all_drivers:
            if not self._has_booking_conflict(driver['driver_id'], booking_datetime, duration):
                available_drivers.append(driver)
        
        return available_drivers
    
    def _has_booking_conflict(self, driver_id, new_booking_datetime, new_duration):
        """Check if driver has conflicting bookings"""
        # Get driver's existing bookings
        query = """
            SELECT date_and_time, duration
            FROM booking
            WHERE driver_id = ? 
              AND status NOT IN ('cancelled', 'completed')
        """
        existing_bookings = self.db.execute_query(query, (driver_id,), fetch_all=True)
        
        if not existing_bookings:
            return False
        
        # Check for overlaps
        for booking in existing_bookings:
            if self.helpers.check_booking_overlap(
                new_booking_datetime,
                new_duration,
                booking['date_and_time'],
                booking['duration']
            ):
                return True
        
        return False
    
    def assign_driver_to_booking(self, booking_id, driver_id, admin_id):
        """Assign a driver to a booking"""
        try:
            # Get booking details
            query = "SELECT * FROM booking WHERE booking_id = ?"
            booking = self.db.execute_query(query, (booking_id,), fetch_one=True)
            
            if not booking:
                return False, "Booking not found"
            
            # Check if booking is already assigned
            if booking['driver_id']:
                return False, "Booking already has a driver assigned"
            
            # Check for conflicts
            if self._has_booking_conflict(driver_id, booking['date_and_time'], booking['duration']):
                return False, "Driver has a conflicting booking at this time"
            
            # Assign driver
            query = """
                UPDATE booking
                SET driver_id = ?, admin_id = ?, status = 'confirmed'
                WHERE booking_id = ?
            """
            self.db.execute_query(query, (driver_id, admin_id, booking_id))
            
            return True, "Driver assigned successfully"
        
        except Exception as e:
            return False, f"Assignment failed: {str(e)}"
    
    def unassign_driver(self, booking_id):
        """Remove driver assignment from booking"""
        try:
            query = """
                UPDATE booking
                SET driver_id = NULL, status = 'pending'
                WHERE booking_id = ?
            """
            self.db.execute_query(query, (booking_id,))
            return True, "Driver unassigned successfully"
        except Exception as e:
            return False, f"Unassignment failed: {str(e)}"
    
    def update_booking_status(self, booking_id, new_status):
        """Update booking status"""
        try:
            query = "UPDATE booking SET status = ? WHERE booking_id = ?"
            self.db.execute_query(query, (new_status, booking_id))
            return True, f"Booking status updated to {new_status}"
        except Exception as e:
            return False, f"Status update failed: {str(e)}"
    
    def get_all_drivers(self):
        """Get all drivers in the system"""
        query = """
            SELECT d.*, v.vehicle_type, v.vehicle_num, v.model
            FROM driver d
            LEFT JOIN vehicle v ON d.driver_id = v.driver_id
            ORDER BY d.name
        """
        results = self.db.execute_query(query, fetch_all=True)
        return results if results else []
    
    def get_all_customers(self):
        """Get all customers in the system"""
        query = "SELECT * FROM customer ORDER BY name"
        results = self.db.execute_query(query, fetch_all=True)
        return results if results else []
    
    def get_system_statistics(self):
        """Get system statistics"""
        stats = {}
        
        # Total bookings
        query = "SELECT COUNT(*) as count FROM booking"
        result = self.db.execute_query(query, fetch_one=True)
        stats['total_bookings'] = result['count'] if result else 0
        
        # Pending bookings
        query = "SELECT COUNT(*) as count FROM booking WHERE status = 'pending'"
        result = self.db.execute_query(query, fetch_one=True)
        stats['pending_bookings'] = result['count'] if result else 0
        
        # Total customers
        query = "SELECT COUNT(*) as count FROM customer"
        result = self.db.execute_query(query, fetch_one=True)
        stats['total_customers'] = result['count'] if result else 0
        
        # Total drivers
        query = "SELECT COUNT(*) as count FROM driver"
        result = self.db.execute_query(query, fetch_one=True)
        stats['total_drivers'] = result['count'] if result else 0
        
        # Available drivers
        query = "SELECT COUNT(*) as count FROM driver WHERE status = 'available'"
        result = self.db.execute_query(query, fetch_one=True)
        stats['available_drivers'] = result['count'] if result else 0
        
        return stats