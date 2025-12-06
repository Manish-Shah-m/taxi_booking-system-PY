"""
Vehicle Model
Represents a vehicle in the system
"""


class Vehicle:
    """Vehicle class"""
    
    def __init__(self, vehicle_id=None, driver_id=None, vehicle_type=None,
                 vehicle_num=None, capacity=None, model=None):
        self.vehicle_id = vehicle_id
        self.driver_id = driver_id
        self.vehicle_type = vehicle_type
        self.vehicle_num = vehicle_num
        self.capacity = capacity
        self.model = model
    
    def to_dict(self):
        """Convert vehicle object to dictionary"""
        return {
            'vehicle_id': self.vehicle_id,
            'driver_id': self.driver_id,
            'vehicle_type': self.vehicle_type,
            'vehicle_num': self.vehicle_num,
            'capacity': self.capacity,
            'model': self.model
        }
    
    @staticmethod
    def from_dict(data):
        """Create Vehicle object from dictionary"""
        return Vehicle(
            vehicle_id=data.get('vehicle_id'),
            driver_id=data.get('driver_id'),
            vehicle_type=data.get('vehicle_type'),
            vehicle_num=data.get('vehicle_num'),
            capacity=data.get('capacity'),
            model=data.get('model')
        )
    
    def __str__(self):
        return f"{self.vehicle_type} - {self.model} ({self.vehicle_num})"