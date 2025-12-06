"""
Driver Controller
Handles driver-related operations
"""

from database.db_manager import get_db
from datetime import datetime


class DriverController:
    """Controller for driver operations"""
    
    def __init__(self):
        self.db = get_db()
    
    def get_assigned_rides(self, driver_id):
        """Get all assigned rides for a driver"""
        query = """
            SELECT b.*, c.name as customer_name, c.phone as customer_phone,
                   t.trip_status, t.trip_start, t.trip_end
            FROM booking b
            JOIN customer c ON b.customer_id = c.customer_id
            LEFT JOIN trip t ON b.booking_id = t.booking_id
            WHERE b.driver_id = ? AND b.status != 'cancelled'
            ORDER BY b.date_and_time ASC
        """
        results = self.db.execute_query(query, (driver_id,), fetch_all=True)
        return results if results else []
    
    def get_upcoming_rides(self, driver_id):
        """Get upcoming rides for a driver"""
        query = """
            SELECT b.*, c.name as customer_name, c.phone as customer_phone
            FROM booking b
            JOIN customer c ON b.customer_id = c.customer_id
            WHERE b.driver_id = ? 
              AND b.status IN ('confirmed', 'pending')
              AND b.date_and_time >= datetime('now')
            ORDER BY b.date_and_time ASC
        """
        results = self.db.execute_query(query, (driver_id,), fetch_all=True)
        return results if results else []
    
    def get_ride_schedule(self, driver_id, start_date=None, end_date=None):
        """Get ride schedule for a specific date range"""
        if not start_date:
            start_date = datetime.now().strftime('%Y-%m-%d')
        
        query = """
            SELECT b.*, c.name as customer_name, c.phone as customer_phone
            FROM booking b
            JOIN customer c ON b.customer_id = c.customer_id
            WHERE b.driver_id = ? 
              AND DATE(b.date_and_time) >= ?
              AND b.status != 'cancelled'
            ORDER BY b.date_and_time ASC
        """
        
        if end_date:
            query = query.replace("ORDER BY", "AND DATE(b.date_and_time) <= ? ORDER BY")
            results = self.db.execute_query(query, (driver_id, start_date, end_date), fetch_all=True)
        else:
            results = self.db.execute_query(query, (driver_id, start_date), fetch_all=True)
        
        return results if results else []
    
    def get_driver_details(self, driver_id):
        """Get driver details with vehicle information"""
        query = """
            SELECT d.*, v.vehicle_type, v.vehicle_num, v.model, v.capacity
            FROM driver d
            LEFT JOIN vehicle v ON d.driver_id = v.driver_id
            WHERE d.driver_id = ?
        """
        result = self.db.execute_query(query, (driver_id,), fetch_one=True)
        return result
    
    def update_driver_status(self, driver_id, status):
        """Update driver availability status"""
        try:
            query = "UPDATE driver SET status = ? WHERE driver_id = ?"
            self.db.execute_query(query, (status, driver_id))
            return True, f"Status updated to {status}"
        except Exception as e:
            return False, f"Status update failed: {str(e)}"