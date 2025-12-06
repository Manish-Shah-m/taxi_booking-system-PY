"""
Base User Model
Parent class for Customer, Driver, and Admin
Demonstrates OOP Inheritance
"""

from abc import ABC, abstractmethod


class User(ABC):
    """Abstract Base User Class"""
    
    def __init__(self, user_id=None, username=None, password=None, name=None, phone=None):
        self.user_id = user_id
        self.username = username
        self.password = password
        self.name = name
        self.phone = phone
    
    @abstractmethod
    def get_role(self):
        """Get user role - must be implemented by child classes"""
        pass
    
    def __str__(self):
        return f"{self.get_role()}: {self.name} ({self.username})"
    
    def __repr__(self):
        return f"<{self.get_role()} id={self.user_id} username={self.username}>"