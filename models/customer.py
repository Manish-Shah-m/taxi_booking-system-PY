"""
Customer Model
Represents a customer in the system
"""

from .user import User


class Customer(User):
    """Customer class inheriting from User"""
    
    def __init__(self, customer_id=None, username=None, password=None, 
                 name=None, address=None, phone=None, email=None, 
                 registered=True, created_at=None):
        super().__init__(customer_id, username, password, name, phone)
        self.customer_id = customer_id
        self.address = address
        self.email = email
        self.registered = registered
        self.created_at = created_at
    
    def get_role(self):
        return "Customer"
    
    def to_dict(self):
        """Convert customer object to dictionary"""
        return {
            'customer_id': self.customer_id,
            'username': self.username,
            'name': self.name,
            'address': self.address,
            'phone': self.phone,
            'email': self.email,
            'registered': self.registered,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        """Create Customer object from dictionary"""
        return Customer(
            customer_id=data.get('customer_id'),
            username=data.get('username'),
            password=data.get('password'),
            name=data.get('name'),
            address=data.get('address'),
            phone=data.get('phone'),
            email=data.get('email'),
            registered=data.get('registered', True),
            created_at=data.get('created_at')
        )