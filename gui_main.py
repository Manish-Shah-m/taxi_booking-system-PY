"""
Taxi Booking System - GUI Application Entry Point
"""

import tkinter as tk
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import DatabaseManager
from gui.styles import COLORS
from gui.login_screen import LoginScreen
from gui.customer_gui import CustomerDashboard
from gui.driver_gui import DriverDashboard
from gui.admin_gui import AdminDashboard


class TaxiBookingApp:
    """Main GUI Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Taxi Booking System")
        self.root.geometry("1200x800")
        self.root.configure(bg=COLORS['bg'])
        
        # Center window
        self.center_window()
        
        # Initialize database
        self.initialize_database()
        
        # Current frame
        self.current_frame = None
        
        # Show login screen
        self.show_login_screen()
    
    def center_window(self):
        """Center window on screen"""
        self.root.update_idletasks()
        width = 1200
        height = 800
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def initialize_database(self):
        """Initialize database"""
        db = DatabaseManager()
        if not os.path.exists(db.db_path):
            print("Initializing database...")
            db.initialize_database()
        else:
            print("Database loaded.")
    
    def clear_frame(self):
        """Clear current frame"""
        if self.current_frame:
            self.current_frame.destroy()
    
    def show_login_screen(self):
        """Show login screen"""
        self.clear_frame()
        self.current_frame = LoginScreen(self.root, self)
    
    def show_customer_dashboard(self, customer):
        """Show customer dashboard"""
        self.clear_frame()
        self.current_frame = CustomerDashboard(self.root, self, customer)
    
    def show_driver_dashboard(self, driver):
        """Show driver dashboard"""
        self.clear_frame()
        self.current_frame = DriverDashboard(self.root, self, driver)
    
    def show_admin_dashboard(self, admin):
        """Show admin dashboard"""
        self.clear_frame()
        self.current_frame = AdminDashboard(self.root, self, admin)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()


if __name__ == "__main__":
    try:
        app = TaxiBookingApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication terminated.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)