"""
Driver Model
Represents a driver in the system
"""

from .user import User


class Driver(User):
    """Driver class inheriting from User"""
    
    def __init__(self, driver_id=None, username=None, password=None,
                 name=None, address=None, phone=None, email=None,
                 license_num=None, status='available', created_at=None):
        super().__init__(driver_id, username, password, name, phone)
        self.driver_id = driver_id
        self.address = address
        self.email = email
        self.license_num = license_num
        self.status = status
        self.created_at = created_at
    
    def get_role(self):
        return "Driver"
    
    def to_dict(self):
        """Convert driver object to dictionary"""
        return {
            'driver_id': self.driver_id,
            'username': self.username,
            'name': self.name,
            'address': self.address,
            'phone': self.phone,
            'email': self.email,
            'license_num': self.license_num,
            'status': self.status,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        """Create Driver object from dictionary"""
        return Driver(
            driver_id=data.get('driver_id'),
            username=data.get('username'),
            password=data.get('password'),
            name=data.get('name'),
            address=data.get('address'),
            phone=data.get('phone'),
            email=data.get('email'),
            license_num=data.get('license_num'),
            status=data.get('status', 'available'),
            created_at=data.get('created_at')
        )