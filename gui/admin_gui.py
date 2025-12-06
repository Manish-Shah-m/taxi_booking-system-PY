"""
Admin Dashboard GUI
"""

import tkinter as tk
from gui.styles import COLORS, FONTS
from gui.widgets import (StyledButton, StyledEntry, StyledLabel, 
                         Card, DataTable, MessageBox)
from controllers import AdminController


class AdminDashboard(tk.Frame):
    """Admin dashboard"""
    
    def __init__(self, parent, app, admin):
        super().__init__(parent, bg=COLORS['bg'])
        self.app = app
        self.admin = admin
        self.controller = AdminController()
        
        self.pack(fill='both', expand=True)
        self.create_widgets()
    
    def create_widgets(self):
        """Create dashboard widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['success'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['success'])
        header_content.pack(fill='both', expand=True, padx=20)
        
        StyledLabel(header_content, text=f"Admin: {self.admin.name}", 
                   style='title', font=FONTS['heading'], 
                   bg=COLORS['success']).pack(side='left')
        
        StyledButton(header_content, text="Logout", 
                    command=self.logout, style='danger').pack(side='right', pady=20)
        
        # Sidebar
        sidebar = tk.Frame(self, bg=COLORS['dark'], width=200)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        StyledLabel(sidebar, text="Menu", style='heading', 
                   bg=COLORS['dark'], fg=COLORS['white']).pack(pady=20)
        
        menu_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("📋 All Bookings", self.show_all_bookings),
            ("✅ Assign Driver", self.show_assign_driver),
            ("🚗 All Drivers", self.show_all_drivers),
            ("👥 All Customers", self.show_all_customers),
        ]
        
        for text, command in menu_items:
            btn = tk.Button(sidebar, text=text, command=command,
                          bg=COLORS['dark'], fg=COLORS['white'],
                          font=FONTS['normal'], relief='flat',
                          cursor='hand2', anchor='w', padx=20, pady=15)
            btn.pack(fill='x')
            btn.bind('<Enter>', lambda e, b=btn: b.config(bg=COLORS['success']))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg=COLORS['dark']))
        
        # Main content area
        self.content_frame = tk.Frame(self, bg=COLORS['bg'])
        self.content_frame.pack(side='right', fill='both', expand=True)
        
        # Show default view
        self.show_dashboard()
    
    def clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        """Show statistics dashboard"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        StyledLabel(container, text="System Statistics", 
                   style='heading').pack(pady=20)
        
        # Get statistics
        stats = self.controller.get_system_statistics()
        
        # Create stat cards
        stats_frame = tk.Frame(container, bg=COLORS['bg'])
        stats_frame.pack(fill='both', expand=True, pady=20)
        
        stat_items = [
            ("Total Bookings", stats['total_bookings'], COLORS['primary']),
            ("Pending Bookings", stats['pending_bookings'], COLORS['warning']),
            ("Total Customers", stats['total_customers'], COLORS['info']),
            ("Total Drivers", stats['total_drivers'], COLORS['secondary']),
            ("Available Drivers", stats['available_drivers'], COLORS['success']),
        ]
        
        for i, (label, value, color) in enumerate(stat_items):
            stat_card = tk.Frame(stats_frame, bg=color, 
                               relief='raised', borderwidth=2)
            stat_card.grid(row=i//2, column=i%2, padx=20, pady=20, 
                         sticky='nsew', ipadx=30, ipady=30)
            
            StyledLabel(stat_card, text=str(value), 
                       font=('Segoe UI', 36, 'bold'), 
                       bg=color, fg=COLORS['white']).pack()
            StyledLabel(stat_card, text=label, 
                       font=FONTS['normal'], 
                       bg=color, fg=COLORS['white']).pack()
        
        stats_frame.columnconfigure(0, weight=1)
        stats_frame.columnconfigure(1, weight=1)
    
    def show_all_bookings(self):
        """Show all bookings"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="All Bookings", style='heading').pack(pady=20)
        
        # Get bookings
        bookings = self.controller.get_all_bookings()
        
        if not bookings:
            StyledLabel(card, text="No bookings found.", 
                       style='normal', bg=COLORS['white']).pack(pady=50)
        else:
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            columns = ('ID', 'Customer', 'Driver', 'Pickup', 'Drop-off', 'Date', 'Status')
            table = DataTable(table_frame, columns=columns, height=15)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for booking in bookings:
                driver = booking['driver_name'] if booking['driver_name'] else 'Not Assigned'
                data.append((
                    booking['booking_id'],
                    booking['customer_name'],
                    driver,
                    booking['pick_up_location'],
                    booking['drop_location'],
                    booking['date_and_time'],
                    booking['status']
                ))
            
            table.insert_data(data)
    
    def show_assign_driver(self):
        """Show assign driver interface"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="Assign Driver to Booking", 
                   style='heading').pack(pady=20)
        
        # Pending bookings
        StyledLabel(card, text="Pending Bookings:", 
                   style='subheading', bg=COLORS['white']).pack(pady=10)
        
        bookings = self.controller.get_all_bookings(status_filter='pending')
        
        if not bookings:
            StyledLabel(card, text="No pending bookings.", 
                       style='normal', bg=COLORS['white']).pack(pady=20)
            return
        
        # Bookings table
        bookings_frame = tk.Frame(card, bg=COLORS['white'])
        bookings_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('ID', 'Customer', 'Pickup', 'Drop-off', 'Date & Time')
        bookings_table = DataTable(bookings_frame, columns=columns, height=8)
        bookings_table.pack(fill='both', expand=True)
        
        bookings_data = []
        for booking in bookings:
            bookings_data.append((
                booking['booking_id'],
                booking['customer_name'],
                booking['pick_up_location'],
                booking['drop_location'],
                booking['date_and_time']
            ))
        
        bookings_table.insert_data(bookings_data)
        
        # Assignment form
        form_frame = tk.Frame(card, bg=COLORS['white'])
        form_frame.pack(fill='x', padx=20, pady=20)
        
        StyledLabel(form_frame, text="Booking ID:", style='normal', 
                   bg=COLORS['white']).grid(row=0, column=0, padx=5, pady=10)
        self.assign_booking_id_entry = StyledEntry(form_frame, width=15)
        self.assign_booking_id_entry.grid(row=0, column=1, padx=5, pady=10)
        
        StyledButton(form_frame, text="Show Available Drivers", 
                    command=self.show_available_drivers,
                    style='secondary').grid(row=0, column=2, padx=5, pady=10)
        
        # Available drivers frame (initially hidden)
        self.drivers_frame = tk.Frame(card, bg=COLORS['white'])
        self.drivers_frame.pack(fill='both', expand=True, padx=10, pady=10)
    
    def show_available_drivers(self):
        """Show available drivers for selected booking"""
        try:
            booking_id = int(self.assign_booking_id_entry.get().strip())
        except ValueError:
            MessageBox.show_error(self, "Error", "Invalid Booking ID")
            return
        
        # Get booking details
        bookings = self.controller.get_all_bookings()
        selected_booking = next((b for b in bookings if b['booking_id'] == booking_id), None)
        
        if not selected_booking:
            MessageBox.show_error(self, "Error", "Booking not found")
            return
        
        # Clear drivers frame
        for widget in self.drivers_frame.winfo_children():
            widget.destroy()
        
        # Get available drivers
        available_drivers = self.controller.get_available_drivers(
            selected_booking['date_and_time'],
            selected_booking['duration']
        )
        
        if not available_drivers:
            StyledLabel(self.drivers_frame, text="No drivers available for this time slot.", 
                       style='normal', bg=COLORS['white']).pack(pady=20)
            return
        
        StyledLabel(self.drivers_frame, text="Available Drivers:", 
                   style='subheading', bg=COLORS['white']).pack(pady=10)
        
        # Drivers table
        columns = ('ID', 'Name', 'Phone', 'Vehicle', 'Status')
        drivers_table = DataTable(self.drivers_frame, columns=columns, height=8)
        drivers_table.pack(fill='both', expand=True, pady=10)
        
        drivers_data = []
        for driver in available_drivers:
            vehicle = f"{driver['vehicle_type']} - {driver['vehicle_num']}" if driver.get('vehicle_type') else 'No vehicle'
            drivers_data.append((
                driver['driver_id'],
                driver['name'],
                driver['phone'],
                vehicle,
                driver['status']
            ))
        
        drivers_table.insert_data(drivers_data)
        
        # Driver selection
        select_frame = tk.Frame(self.drivers_frame, bg=COLORS['white'])
        select_frame.pack(pady=20)
        
        StyledLabel(select_frame, text="Driver ID:", style='normal', 
                   bg=COLORS['white']).pack(side='left', padx=5)
        self.assign_driver_id_entry = StyledEntry(select_frame, width=15)
        self.assign_driver_id_entry.pack(side='left', padx=5)
        
        StyledButton(select_frame, text="Assign Driver", 
                    command=lambda: self.assign_driver(booking_id),
                    style='success').pack(side='left', padx=5)
    
    def assign_driver(self, booking_id):
        """Assign driver to booking"""
        try:
            driver_id = int(self.assign_driver_id_entry.get().strip())
        except ValueError:
            MessageBox.show_error(self, "Error", "Invalid Driver ID")
            return
        
        if MessageBox.ask_confirmation(self, "Confirm Assignment", 
                                      f"Assign driver #{driver_id} to booking #{booking_id}?"):
            success, message = self.controller.assign_driver_to_booking(
                booking_id, driver_id, self.admin.admin_id
            )
            
            if success:
                MessageBox.show_success(self, "Success", message)
                self.show_all_bookings()
            else:
                MessageBox.show_error(self, "Error", message)
    
    def show_all_drivers(self):
        """Show all drivers"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="All Drivers", style='heading').pack(pady=20)
        
        # Get drivers
        drivers = self.controller.get_all_drivers()
        
        if not drivers:
            StyledLabel(card, text="No drivers found.", 
                       style='normal', bg=COLORS['white']).pack(pady=50)
        else:
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            columns = ('ID', 'Name', 'Phone', 'License', 'Status', 'Vehicle')
            table = DataTable(table_frame, columns=columns, height=15)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for driver in drivers:
                vehicle = f"{driver['vehicle_type']} - {driver['vehicle_num']}" if driver.get('vehicle_type') else 'No vehicle'
                data.append((
                    driver['driver_id'],
                    driver['name'],
                    driver['phone'],
                    driver['license_num'],
                    driver['status'],
                    vehicle
                ))
            
            table.insert_data(data)
    
    def show_all_customers(self):
        """Show all customers"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="All Customers", style='heading').pack(pady=20)
        
        # Get customers
        customers = self.controller.get_all_customers()
        
        if not customers:
            StyledLabel(card, text="No customers found.", 
                       style='normal', bg=COLORS['white']).pack(pady=50)
        else:
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            columns = ('ID', 'Name', 'Phone', 'Email', 'Address')
            table = DataTable(table_frame, columns=columns, height=15)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for customer in customers:
                data.append((
                    customer['customer_id'],
                    customer['name'],
                    customer['phone'],
                    customer['email'],
                    customer['address']
                ))
            
            table.insert_data(data)
    
    def logout(self):
        """Logout admin"""
        if MessageBox.ask_confirmation(self, "Logout", "Are you sure you want to logout?"):
            self.app.show_login_screen()