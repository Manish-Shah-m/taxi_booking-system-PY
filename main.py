"""
Taxi Booking System - Main Application
Entry point for the application
"""

import sys
import os
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import APP_NAME, APP_VERSION
from database.db_manager import DatabaseManager
from controllers.auth_controller import AuthController
from controllers.customer_controller import CustomerController
from controllers.driver_controller import DriverController
from controllers.admin_controller import AdminController
from utils.validators import Validator
from utils.helpers import Helpers


class TaxiBookingSystem:
    """Main application class"""
    
    def __init__(self):
        self.db = DatabaseManager()
        self.auth_controller = AuthController()
        self.customer_controller = CustomerController()
        self.driver_controller = DriverController()
        self.admin_controller = AdminController()
        self.validator = Validator()
        self.helpers = Helpers()
        self.current_user = None
        self.user_type = None
    
    def initialize(self):
        """Initialize the system"""
        # Check if database exists
        if not os.path.exists(self.db.db_path):
            print("Initializing database for the first time...")
            self.db.initialize_database()
        else:
            print("Database found. Loading system...")
    
    def run(self):
        """Main application loop"""
        self.initialize()
        
        while True:
            self.helpers.clear_screen()
            self.show_main_menu()
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.customer_menu()
            elif choice == '2':
                self.driver_menu()
            elif choice == '3':
                self.admin_menu()
            elif choice == '4':
                print("\n👋 Thank you for using Taxi Booking System!")
                break
            else:
                print("❌ Invalid choice. Please try again.")
                self.helpers.press_enter_to_continue()
    
    def show_main_menu(self):
        """Display main menu"""
        self.helpers.print_header(f"{APP_NAME} v{APP_VERSION}")
        print("\n1. Customer Login/Register")
        print("2. Driver Login")
        print("3. Admin Login")
        print("4. Exit")
    
    # ==================== CUSTOMER FUNCTIONS ====================
    
    def customer_menu(self):
        """Customer menu"""
        self.helpers.clear_screen()
        self.helpers.print_header("Customer Portal")
        print("\n1. Login")
        print("2. Register")
        print("3. Back to Main Menu")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            self.customer_login()
        elif choice == '2':
            self.customer_register()
        elif choice == '3':
            return
        else:
            print("❌ Invalid choice.")
            self.helpers.press_enter_to_continue()
    
    def customer_login(self):
        """Customer login"""
        self.helpers.clear_screen()
        self.helpers.print_header("Customer Login")
        
        username = input("\nUsername: ").strip()
        password = input("Password: ").strip()
        
        customer = self.auth_controller.login_customer(username, password)
        
        if customer:
            print(f"\n✅ Welcome, {customer.name}!")
            self.current_user = customer
            self.user_type = 'customer'
            self.helpers.press_enter_to_continue()
            self.customer_dashboard()
        else:
            print("\n❌ Invalid credentials. Please try again.")
            self.helpers.press_enter_to_continue()
    
    def customer_register(self):
        """Customer registration"""
        self.helpers.clear_screen()
        self.helpers.print_header("Customer Registration")
        
        print("\nPlease provide the following information:")
        
        # Username
        while True:
            username = input("\nUsername: ").strip()
            is_valid, message = self.validator.validate_username(username)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Password
        while True:
            password = input("Password: ").strip()
            is_valid, message = self.validator.validate_password(password)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Name
        name = input("Full Name: ").strip()
        
        # Address
        address = input("Address: ").strip()
        
        # Phone
        while True:
            phone = input("Phone Number (10 digits): ").strip()
            is_valid, message = self.validator.validate_phone(phone)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Email
        while True:
            email = input("Email: ").strip()
            is_valid, message = self.validator.validate_email(email)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Register customer
        customer_data = {
            'username': username,
            'password': password,
            'name': name,
            'address': address,
            'phone': phone,
            'email': email
        }
        
        success, message = self.auth_controller.register_customer(customer_data)
        
        if success:
            print(f"\n✅ {message}")
            print("You can now login with your credentials.")
        else:
            print(f"\n❌ {message}")
        
        self.helpers.press_enter_to_continue()
    
    def customer_dashboard(self):
        """Customer dashboard"""
        while True:
            self.helpers.clear_screen()
            self.helpers.print_header(f"Customer Dashboard - {self.current_user.name}")
            
            print("\n1. Book a Taxi")
            print("2. View My Bookings")
            print("3. Update Booking")
            print("4. Cancel Booking")
            print("5. Logout")
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.book_taxi()
            elif choice == '2':
                self.view_customer_bookings()
            elif choice == '3':
                self.update_booking()
            elif choice == '4':
                self.cancel_booking()
            elif choice == '5':
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ Invalid choice.")
                self.helpers.press_enter_to_continue()
    
    def book_taxi(self):
        """Book a taxi"""
        self.helpers.clear_screen()
        self.helpers.print_header("Book a Taxi")
        
        print("\nEnter booking details:")
        
        # Pickup location
        pickup = input("\nPickup Location: ").strip()
        if not pickup:
            print("❌ Pickup location cannot be empty.")
            self.helpers.press_enter_to_continue()
            return
        
        # Drop-off location
        dropoff = input("Drop-off Location: ").strip()
        if not dropoff:
            print("❌ Drop-off location cannot be empty.")
            self.helpers.press_enter_to_continue()
            return
        
        # Date
        while True:
            date = input("Date (YYYY-MM-DD): ").strip()
            is_valid, message = self.validator.validate_date(date)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Time
        while True:
            time = input("Time (HH:MM): ").strip()
            is_valid, message = self.validator.validate_time(time)
            if is_valid:
                break
            print(f"❌ {message}")
        
        # Create booking
        booking_data = {
            'pickup': pickup,
            'dropoff': dropoff,
            'date': date,
            'time': time
        }
        
        success, message = self.customer_controller.create_booking(
            self.current_user.customer_id,
            booking_data
        )
        
        if success:
            print(f"\n✅ {message}")
            print("\nNote: An admin will assign a driver to your booking soon.")
        else:
            print(f"\n❌ {message}")
        
        self.helpers.press_enter_to_continue()
    
    def view_customer_bookings(self):
        """View customer bookings"""
        self.helpers.clear_screen()
        self.helpers.print_header("My Bookings")
        
        bookings = self.customer_controller.get_customer_bookings(self.current_user.customer_id)
        
        if not bookings:
            print("\n📭 You have no bookings yet.")
        else:
            print(f"\n{'ID':<5} {'Pickup':<20} {'Drop-off':<20} {'Date & Time':<20} {'Status':<12} {'Driver':<15}")
            print("-" * 110)
            
            for booking in bookings:
                driver_name = booking['driver_name'] if booking['driver_name'] else 'Not Assigned'
                print(f"{booking['booking_id']:<5} {booking['pick_up_location']:<20} {booking['drop_location']:<20} "
                      f"{booking['date_and_time']:<20} {booking['status']:<12} {driver_name:<15}")
        
        self.helpers.press_enter_to_continue()
    
    def update_booking(self):
        """Update a booking"""
        self.helpers.clear_screen()
        self.helpers.print_header("Update Booking")
        
        # Show bookings first
        bookings = self.customer_controller.get_customer_bookings(self.current_user.customer_id)
        
        if not bookings:
            print("\n📭 You have no bookings to update.")
            self.helpers.press_enter_to_continue()
            return
        
        print(f"\n{'ID':<5} {'Pickup':<20} {'Drop-off':<20} {'Date & Time':<20} {'Status':<12}")
        print("-" * 90)
        
        for booking in bookings:
            if booking['status'] not in ['completed', 'cancelled']:
                print(f"{booking['booking_id']:<5} {booking['pick_up_location']:<20} {booking['drop_location']:<20} "
                      f"{booking['date_and_time']:<20} {booking['status']:<12}")
        
        try:
            booking_id = int(input("\nEnter Booking ID to update (0 to cancel): ").strip())
            
            if booking_id == 0:
                return
            
            # Get new details
            print("\nEnter new booking details:")
            
            pickup = input("Pickup Location: ").strip()
            dropoff = input("Drop-off Location: ").strip()
            
            while True:
                date = input("Date (YYYY-MM-DD): ").strip()
                is_valid, message = self.validator.validate_date(date)
                if is_valid:
                    break
                print(f"❌ {message}")
            
            while True:
                time = input("Time (HH:MM): ").strip()
                is_valid, message = self.validator.validate_time(time)
                if is_valid:
                    break
                print(f"❌ {message}")
            
            update_data = {
                'pickup': pickup,
                'dropoff': dropoff,
                'date': date,
                'time': time
            }
            
            success, message = self.customer_controller.update_booking(
                booking_id,
                self.current_user.customer_id,
                update_data
            )
            
            if success:
                print(f"\n✅ {message}")
            else:
                print(f"\n❌ {message}")
        
        except ValueError:
            print("❌ Invalid input.")
        
        self.helpers.press_enter_to_continue()
    
    def cancel_booking(self):
        """Cancel a booking"""
        self.helpers.clear_screen()
        self.helpers.print_header("Cancel Booking")
        
        # Show bookings first
        bookings = self.customer_controller.get_customer_bookings(self.current_user.customer_id)
        
        if not bookings:
            print("\n📭 You have no bookings to cancel.")
            self.helpers.press_enter_to_continue()
            return
        
        print(f"\n{'ID':<5} {'Pickup':<20} {'Drop-off':<20} {'Date & Time':<20} {'Status':<12}")
        print("-" * 90)
        
        for booking in bookings:
            if booking['status'] not in ['completed', 'cancelled']:
                print(f"{booking['booking_id']:<5} {booking['pick_up_location']:<20} {booking['drop_location']:<20} "
                      f"{booking['date_and_time']:<20} {booking['status']:<12}")
        
        try:
            booking_id = int(input("\nEnter Booking ID to cancel (0 to go back): ").strip())
            
            if booking_id == 0:
                return
            
            confirm = input(f"Are you sure you want to cancel booking #{booking_id}? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                success, message = self.customer_controller.cancel_booking(
                    booking_id,
                    self.current_user.customer_id
                )
                
                if success:
                    print(f"\n✅ {message}")
                else:
                    print(f"\n❌ {message}")
            else:
                print("\n❌ Cancellation aborted.")
        
        except ValueError:
            print("❌ Invalid input.")
        
        self.helpers.press_enter_to_continue()
    
    # ==================== DRIVER FUNCTIONS ====================
    
    def driver_menu(self):
        """Driver menu"""
        self.helpers.clear_screen()
        self.helpers.print_header("Driver Portal")
        
        username = input("\nUsername: ").strip()
        password = input("Password: ").strip()
        
        driver = self.auth_controller.login_driver(username, password)
        
        if driver:
            print(f"\n✅ Welcome, {driver.name}!")
            self.current_user = driver
            self.user_type = 'driver'
            self.helpers.press_enter_to_continue()
            self.driver_dashboard()
        else:
            print("\n❌ Invalid credentials. Please try again.")
            self.helpers.press_enter_to_continue()
    
    def driver_dashboard(self):
        """Driver dashboard"""
        while True:
            self.helpers.clear_screen()
            self.helpers.print_header(f"Driver Dashboard - {self.current_user.name}")
            
            print("\n1. View Assigned Rides")
            print("2. View Ride Schedule")
            print("3. View My Profile")
            print("4. Logout")
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.view_assigned_rides()
            elif choice == '2':
                self.view_ride_schedule()
            elif choice == '3':
                self.view_driver_profile()
            elif choice == '4':
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ Invalid choice.")
                self.helpers.press_enter_to_continue()
    
    def view_assigned_rides(self):
        """View assigned rides"""
        self.helpers.clear_screen()
        self.helpers.print_header("Assigned Rides")
        
        rides = self.driver_controller.get_assigned_rides(self.current_user.driver_id)
        
        if not rides:
            print("\n📭 You have no assigned rides.")
        else:
            print(f"\n{'ID':<5} {'Customer':<20} {'Pickup':<20} {'Drop-off':<20} {'Date & Time':<20} {'Status':<12}")
            print("-" * 115)
            
            for ride in rides:
                print(f"{ride['booking_id']:<5} {ride['customer_name']:<20} {ride['pick_up_location']:<20} "
                      f"{ride['drop_location']:<20} {ride['date_and_time']:<20} {ride['status']:<12}")
        
        self.helpers.press_enter_to_continue()
    
    def view_ride_schedule(self):
        """View ride schedule"""
        self.helpers.clear_screen()
        self.helpers.print_header("Ride Schedule")
        
        rides = self.driver_controller.get_ride_schedule(self.current_user.driver_id)
        
        if not rides:
            print("\n📭 You have no scheduled rides.")
        else:
            print(f"\n{'ID':<5} {'Customer':<20} {'Phone':<15} {'Pickup':<20} {'Date & Time':<20}")
            print("-" * 100)
            
            for ride in rides:
                print(f"{ride['booking_id']:<5} {ride['customer_name']:<20} {ride['customer_phone']:<15} "
                      f"{ride['pick_up_location']:<20} {ride['date_and_time']:<20}")
        
        self.helpers.press_enter_to_continue()
    
    def view_driver_profile(self):
        """View driver profile"""
        self.helpers.clear_screen()
        self.helpers.print_header("My Profile")
        
        driver_details = self.driver_controller.get_driver_details(self.current_user.driver_id)
        
        if driver_details:
            print(f"\nName: {driver_details['name']}")
            print(f"Phone: {driver_details['phone']}")
            print(f"Email: {driver_details['email']}")
            print(f"License Number: {driver_details['license_num']}")
            print(f"Status: {driver_details['status']}")
            
            if driver_details.get('vehicle_type'):
                print(f"\nVehicle Type: {driver_details['vehicle_type']}")
                print(f"Vehicle Number: {driver_details['vehicle_num']}")
                print(f"Model: {driver_details['model']}")
                print(f"Capacity: {driver_details['capacity']} passengers")
        
        self.helpers.press_enter_to_continue()
    
    # ==================== ADMIN FUNCTIONS ====================
    
    def admin_menu(self):
        """Admin menu"""
        self.helpers.clear_screen()
        self.helpers.print_header("Admin Portal")
        
        username = input("\nUsername: ").strip()
        password = input("Password: ").strip()
        
        admin = self.auth_controller.login_admin(username, password)
        
        if admin:
            print(f"\n✅ Welcome, {admin.name}!")
            self.current_user = admin
            self.user_type = 'admin'
            self.helpers.press_enter_to_continue()
            self.admin_dashboard()
        else:
            print("\n❌ Invalid credentials. Please try again.")
            self.helpers.press_enter_to_continue()
    
    def admin_dashboard(self):
        """Admin dashboard"""
        while True:
            self.helpers.clear_screen()
            self.helpers.print_header(f"Admin Dashboard - {self.current_user.name}")
            
            # Show statistics
            stats = self.admin_controller.get_system_statistics()
            print(f"\n📊 System Statistics:")
            print(f"   Total Bookings: {stats['total_bookings']}")
            print(f"   Pending Bookings: {stats['pending_bookings']}")
            print(f"   Total Customers: {stats['total_customers']}")
            print(f"   Total Drivers: {stats['total_drivers']}")
            print(f"   Available Drivers: {stats['available_drivers']}")
            
            print("\n" + "=" * 60)
            print("\n1. View All Bookings")
            print("2. Assign Driver to Booking")
            print("3. View All Drivers")
            print("4. View All Customers")
            print("5. Update Booking Status")
            print("6. Logout")
            
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.view_all_bookings()
            elif choice == '2':
                self.assign_driver()
            elif choice == '3':
                self.view_all_drivers()
            elif choice == '4':
                self.view_all_customers()
            elif choice == '5':
                self.update_booking_status()
            elif choice == '6':
                self.current_user = None
                self.user_type = None
                break
            else:
                print("❌ Invalid choice.")
                self.helpers.press_enter_to_continue()
    
    def view_all_bookings(self):
        """View all bookings"""
        self.helpers.clear_screen()
        self.helpers.print_header("All Bookings")
        
        bookings = self.admin_controller.get_all_bookings()
        
        if not bookings:
            print("\n📭 No bookings found.")
        else:
            print(f"\n{'ID':<5} {'Customer':<20} {'Driver':<20} {'Pickup':<15} {'Date':<20} {'Status':<10}")
            print("-" * 110)
            
            for booking in bookings:
                driver_name = booking['driver_name'] if booking['driver_name'] else 'Not Assigned'
                print(f"{booking['booking_id']:<5} {booking['customer_name']:<20} {driver_name:<20} "
                      f"{booking['pick_up_location']:<15} {booking['date_and_time']:<20} {booking['status']:<10}")
        
        self.helpers.press_enter_to_continue()
    
    def assign_driver(self):
        """Assign driver to booking"""
        self.helpers.clear_screen()
        self.helpers.print_header("Assign Driver to Booking")
        
        # Show pending bookings
        bookings = self.admin_controller.get_all_bookings(status_filter='pending')
        
        if not bookings:
            print("\n📭 No pending bookings found.")
            self.helpers.press_enter_to_continue()
            return
        
        print("\nPending Bookings:")
        print(f"\n{'ID':<5} {'Customer':<20} {'Pickup':<20} {'Drop-off':<20} {'Date & Time':<20}")
        print("-" * 105)
        
        for booking in bookings:
            print(f"{booking['booking_id']:<5} {booking['customer_name']:<20} {booking['pick_up_location']:<20} "
                  f"{booking['drop_location']:<20} {booking['date_and_time']:<20}")
        
        try:
            booking_id = int(input("\nEnter Booking ID to assign driver (0 to cancel): ").strip())
            
            if booking_id == 0:
                return
            
            # Get booking details
            selected_booking = next((b for b in bookings if b['booking_id'] == booking_id), None)
            
            if not selected_booking:
                print("❌ Invalid booking ID.")
                self.helpers.press_enter_to_continue()
                return
            
            # Get available drivers
            available_drivers = self.admin_controller.get_available_drivers(
                selected_booking['date_and_time'],
                selected_booking['duration']
            )
            
            if not available_drivers:
                print("\n❌ No drivers available for this time slot.")
                self.helpers.press_enter_to_continue()
                return
            
            print("\nAvailable Drivers:")
            print(f"\n{'ID':<5} {'Name':<20} {'Phone':<15} {'Vehicle':<30}")
            print("-" * 80)
            
            for driver in available_drivers:
                vehicle_info = f"{driver['vehicle_type']} - {driver['vehicle_num']}" if driver.get('vehicle_type') else 'No vehicle'
                print(f"{driver['driver_id']:<5} {driver['name']:<20} {driver['phone']:<15} {vehicle_info:<30}")
            
            driver_id = int(input("\nEnter Driver ID to assign (0 to cancel): ").strip())
            
            if driver_id == 0:
                return
            
            # Confirm assignment
            confirm = input(f"Assign driver #{driver_id} to booking #{booking_id}? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                success, message = self.admin_controller.assign_driver_to_booking(
                    booking_id,
                    driver_id,
                    self.current_user.admin_id
                )
                
                if success:
                    print(f"\n✅ {message}")
                else:
                    print(f"\n❌ {message}")
            else:
                print("\n❌ Assignment cancelled.")
        
        except ValueError:
            print("❌ Invalid input.")
        
        self.helpers.press_enter_to_continue()
    
    def view_all_drivers(self):
        """View all drivers"""
        self.helpers.clear_screen()
        self.helpers.print_header("All Drivers")
        
        drivers = self.admin_controller.get_all_drivers()
        
        if not drivers:
            print("\n📭 No drivers found.")
        else:
            print(f"\n{'ID':<5} {'Name':<20} {'Phone':<15} {'License':<15} {'Status':<10} {'Vehicle':<20}")
            print("-" * 100)
            
            for driver in drivers:
                vehicle_info = f"{driver['vehicle_type']} - {driver['vehicle_num']}" if driver.get('vehicle_type') else 'No vehicle'
                print(f"{driver['driver_id']:<5} {driver['name']:<20} {driver['phone']:<15} "
                      f"{driver['license_num']:<15} {driver['status']:<10} {vehicle_info:<20}")
        
        self.helpers.press_enter_to_continue()
    
    def view_all_customers(self):
        """View all customers"""
        self.helpers.clear_screen()
        self.helpers.print_header("All Customers")
        
        customers = self.admin_controller.get_all_customers()
        
        if not customers:
            print("\n📭 No customers found.")
        else:
            print(f"\n{'ID':<5} {'Name':<20} {'Phone':<15} {'Email':<30} {'Address':<30}")
            print("-" * 110)
            
            for customer in customers:
                print(f"{customer['customer_id']:<5} {customer['name']:<20} {customer['phone']:<15} "
                      f"{customer['email']:<30} {customer['address']:<30}")
        
        self.helpers.press_enter_to_continue()
    
    def update_booking_status(self):
        """Update booking status"""
        self.helpers.clear_screen()
        self.helpers.print_header("Update Booking Status")
        
        bookings = self.admin_controller.get_all_bookings()
        
        if not bookings:
            print("\n📭 No bookings found.")
            self.helpers.press_enter_to_continue()
            return
        
        print(f"\n{'ID':<5} {'Customer':<20} {'Pickup':<20} {'Date':<20} {'Status':<10}")
        print("-" * 85)
        
        for booking in bookings:
            print(f"{booking['booking_id']:<5} {booking['customer_name']:<20} {booking['pick_up_location']:<20} "
                  f"{booking['date_and_time']:<20} {booking['status']:<10}")
        
        try:
            booking_id = int(input("\nEnter Booking ID (0 to cancel): ").strip())
            
            if booking_id == 0:
                return
            
            print("\nStatus Options:")
            print("1. pending")
            print("2. confirmed")
            print("3. completed")
            print("4. cancelled")
            
            status_choice = input("\nEnter status number: ").strip()
            
            status_map = {
                '1': 'pending',
                '2': 'confirmed',
                '3': 'completed',
                '4': 'cancelled'
            }
            
            if status_choice in status_map:
                new_status = status_map[status_choice]
                success, message = self.admin_controller.update_booking_status(booking_id, new_status)
                
                if success:
                    print(f"\n✅ {message}")
                else:
                    print(f"\n❌ {message}")
            else:
                print("❌ Invalid status choice.")
        
        except ValueError:
            print("❌ Invalid input.")
        
        self.helpers.press_enter_to_continue()


# Application Entry Point
if __name__ == "__main__":
    try:
        app = TaxiBookingSystem()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)