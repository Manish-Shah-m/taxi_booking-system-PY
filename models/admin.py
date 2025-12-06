"""
Admin Model
Represents an administrator in the system
"""

from .user import User


class Admin(User):
    """Admin class inheriting from User"""
    
    def __init__(self, admin_id=None, username=None, password=None,
                 name=None, phone=None, created_at=None):
        super().__init__(admin_id, username, password, name, phone)
        self.admin_id = admin_id
        self.created_at = created_at
    
    def get_role(self):
        return "Admin"
    
    def to_dict(self):
        """Convert admin object to dictionary"""
        return {
            'admin_id': self.admin_id,
            'username': self.username,
            'name': self.name,
            'phone': self.phone,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        """Create Admin object from dictionary"""
        return Admin(
            admin_id=data.get('admin_id'),
            username=data.get('username'),
            password=data.get('password'),
            name=data.get('name'),
            phone=data.get('phone'),
            created_at=data.get('created_at')
        )