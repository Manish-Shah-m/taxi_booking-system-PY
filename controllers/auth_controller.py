"""
Authentication Controller
Handles user authentication for all user types
Pattern Recognition: Reused login logic for all user types
"""

from database.db_manager import get_db
from models.customer import Customer
from models.driver import Driver
from models.admin import Admin


class AuthController:
    """Authentication controller for all user types"""
    
    def __init__(self):
        self.db = get_db()
    
    def login_customer(self, username, password):
        """Authenticate customer"""
        query = "SELECT * FROM customer WHERE username = ? AND password = ?"
        result = self.db.execute_query(query, (username, password), fetch_one=True)
        
        if result:
            return Customer.from_dict(result)
        return None
    
    def login_driver(self, username, password):
        """Authenticate driver"""
        query = "SELECT * FROM driver WHERE username = ? AND password = ?"
        result = self.db.execute_query(query, (username, password), fetch_one=True)
        
        if result:
            return Driver.from_dict(result)
        return None
    
    def login_admin(self, username, password):
        """Authenticate admin"""
        query = "SELECT * FROM admin WHERE username = ? AND password = ?"
        result = self.db.execute_query(query, (username, password), fetch_one=True)
        
        if result:
            return Admin.from_dict(result)
        return None
    
    def register_customer(self, customer_data):
        """Register a new customer"""
        try:
            # Check if username already exists
            if self._username_exists('customer', customer_data['username']):
                return False, "Username already exists"
            
            # Check if email already exists
            if self._email_exists('customer', customer_data['email']):
                return False, "Email already exists"
            
            # Check if phone already exists
            if self._phone_exists('customer', customer_data['phone']):
                return False, "Phone number already exists"
            
            # Insert new customer
            query = """
                INSERT INTO customer (username, password, name, address, phone, email)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            customer_id = self.db.execute_query(query, (
                customer_data['username'],
                customer_data['password'],
                customer_data['name'],
                customer_data['address'],
                customer_data['phone'],
                customer_data['email']
            ))
            
            return True, f"Customer registered successfully with ID: {customer_id}"
        
        except Exception as e:
            return False, f"Registration failed: {str(e)}"
    
    def _username_exists(self, table, username):
        """Check if username exists in specified table"""
        query = f"SELECT * FROM {table} WHERE username = ?"
        result = self.db.execute_query(query, (username,), fetch_one=True)
        return result is not None
    
    def _email_exists(self, table, email):
        """Check if email exists in specified table"""
        query = f"SELECT * FROM {table} WHERE email = ?"
        result = self.db.execute_query(query, (email,), fetch_one=True)
        return result is not None
    
    def _phone_exists(self, table, phone):
        """Check if phone exists in specified table"""
        query = f"SELECT * FROM {table} WHERE phone = ?"
        result = self.db.execute_query(query, (phone,), fetch_one=True)
        return result is not None