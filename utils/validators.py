"""
Validation utilities for input validation
"""

import re
from datetime import datetime
from config.settings import MIN_PASSWORD_LENGTH, PHONE_LENGTH, DATE_FORMAT, TIME_FORMAT


class Validator:
    """Input validation class"""
    
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return True, "Valid email"
        return False, "Invalid email format. Example: user@example.com"
    
    @staticmethod
    def validate_phone(phone):
        """Validate phone number"""
        # Remove spaces and dashes
        phone = phone.replace(" ", "").replace("-", "")
        
        if len(phone) == PHONE_LENGTH and phone.isdigit():
            return True, "Valid phone number"
        return False, f"Phone number must be exactly {PHONE_LENGTH} digits"
    
    @staticmethod
    def validate_password(password):
        """Validate password strength"""
        if len(password) < MIN_PASSWORD_LENGTH:
            return False, f"Password must be at least {MIN_PASSWORD_LENGTH} characters long"
        return True, "Valid password"
    
    @staticmethod
    def validate_username(username):
        """Validate username"""
        if len(username) < 3:
            return False, "Username must be at least 3 characters long"
        if not username.isalnum():
            return False, "Username must contain only letters and numbers"
        return True, "Valid username"
    
    @staticmethod
    def validate_date(date_string):
        """Validate date format (YYYY-MM-DD)"""
        try:
            date_obj = datetime.strptime(date_string, DATE_FORMAT)
            if date_obj < datetime.now():
                return False, "Date cannot be in the past"
            return True, "Valid date"
        except ValueError:
            return False, f"Invalid date format. Use {DATE_FORMAT} (e.g., 2024-12-25)"
    
    @staticmethod
    def validate_time(time_string):
        """Validate time format (HH:MM)"""
        try:
            datetime.strptime(time_string, TIME_FORMAT)
            return True, "Valid time"
        except ValueError:
            return False, f"Invalid time format. Use {TIME_FORMAT} (e.g., 14:30)"
    
    @staticmethod
    def validate_not_empty(value, field_name="Field"):
        """Validate that a field is not empty"""
        if not value or not value.strip():
            return False, f"{field_name} cannot be empty"
        return True, "Valid"
    
    @staticmethod
    def validate_positive_number(value, field_name="Value"):
        """Validate positive number"""
        try:
            num = float(value)
            if num <= 0:
                return False, f"{field_name} must be a positive number"
            return True, "Valid number"
        except ValueError:
            return False, f"{field_name} must be a valid number"