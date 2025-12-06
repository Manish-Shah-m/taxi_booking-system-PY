"""
Payment Model
Represents a payment transaction
"""

from datetime import datetime


class Payment:
    """Payment class"""
    
    def __init__(self, payment_id=None, booking_id=None, amount=0.0,
                 payment_method='cash', payment_status='pending',
                 payment_date=None):
        self.payment_id = payment_id
        self.booking_id = booking_id
        self.amount = amount
        self.payment_method = payment_method
        self.payment_status = payment_status
        self.payment_date = payment_date or datetime.now()
    
    def to_dict(self):
        """Convert payment object to dictionary"""
        return {
            'payment_id': self.payment_id,
            'booking_id': self.booking_id,
            'amount': self.amount,
            'payment_method': self.payment_method,
            'payment_status': self.payment_status,
            'payment_date': self.payment_date
        }
    
    @staticmethod
    def from_dict(data):
        """Create Payment object from dictionary"""
        return Payment(
            payment_id=data.get('payment_id'),
            booking_id=data.get('booking_id'),
            amount=data.get('amount', 0.0),
            payment_method=data.get('payment_method', 'cash'),
            payment_status=data.get('payment_status', 'pending'),
            payment_date=data.get('payment_date')
        )
    
    def __str__(self):
        return f"Payment #{self.payment_id}: ${self.amount} ({self.payment_status})"