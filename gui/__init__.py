"""
GUI Package for Taxi Booking System
Contains all GUI-related modules and components
"""

__version__ = '1.0.0'
__author__ = 'Your Name'

from .styles import COLORS, FONTS, BUTTON_STYLE
from .widgets import StyledButton, StyledEntry, StyledLabel, Card, DataTable, MessageBox

__all__ = [
    'COLORS',
    'FONTS', 
    'BUTTON_STYLE',
    'StyledButton',
    'StyledEntry',
    'StyledLabel',
    'Card',
    'DataTable',
    'MessageBox'
]