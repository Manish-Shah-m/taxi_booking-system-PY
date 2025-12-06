"""
Driver Dashboard GUI
"""

import tkinter as tk
from gui.styles import COLORS, FONTS
from gui.widgets import (StyledButton, StyledLabel, Card, DataTable, MessageBox)
from controllers import DriverController


class DriverDashboard(tk.Frame):
    """Driver dashboard"""
    
    def __init__(self, parent, app, driver):
        super().__init__(parent, bg=COLORS['bg'])
        self.app = app
        self.driver = driver
        self.controller = DriverController()
        
        self.pack(fill='both', expand=True)
        self.create_widgets()
    
    def create_widgets(self):
        """Create dashboard widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['secondary'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['secondary'])
        header_content.pack(fill='both', expand=True, padx=20)
        
        StyledLabel(header_content, text=f"Driver: {self.driver.name}", 
                   style='title', font=FONTS['heading'], 
                   bg=COLORS['secondary']).pack(side='left')
        
        StyledButton(header_content, text="Logout", 
                    command=self.logout, style='danger').pack(side='right', pady=20)
        
        # Sidebar
        sidebar = tk.Frame(self, bg=COLORS['dark'], width=200)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        StyledLabel(sidebar, text="Menu", style='heading', 
                   bg=COLORS['dark'], fg=COLORS['white']).pack(pady=20)
        
        menu_items = [
            ("🚗 Assigned Rides", self.show_assigned_rides),
            ("📅 Ride Schedule", self.show_ride_schedule),
            ("👤 My Profile", self.show_profile),
        ]
        
        for text, command in menu_items:
            btn = tk.Button(sidebar, text=text, command=command,
                          bg=COLORS['dark'], fg=COLORS['white'],
                          font=FONTS['normal'], relief='flat',
                          cursor='hand2', anchor='w', padx=20, pady=15)
            btn.pack(fill='x')
            btn.bind('<Enter>', lambda e, b=btn: b.config(bg=COLORS['secondary']))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg=COLORS['dark']))
        
        # Main content area
        self.content_frame = tk.Frame(self, bg=COLORS['bg'])
        self.content_frame.pack(side='right', fill='both', expand=True)
        
        # Show default view
        self.show_assigned_rides()
    
    def clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_assigned_rides(self):
        """Show assigned rides"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="My Assigned Rides", style='heading').pack(pady=20)
        
        # Get rides
        rides = self.controller.get_assigned_rides(self.driver.driver_id)
        
        if not rides:
            StyledLabel(card, text="No assigned rides.", 
                       style='normal', bg=COLORS['white']).pack(pady=50)
        else:
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            columns = ('ID', 'Customer', 'Phone', 'Pickup', 'Drop-off', 'Date & Time', 'Status')
            table = DataTable(table_frame, columns=columns, height=15)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for ride in rides:
                data.append((
                    ride['booking_id'],
                    ride['customer_name'],
                    ride['customer_phone'],
                    ride['pick_up_location'],
                    ride['drop_location'],
                    ride['date_and_time'],
                    ride['status']
                ))
            
            table.insert_data(data)
    
    def show_ride_schedule(self):
        """Show ride schedule"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="Upcoming Ride Schedule", style='heading').pack(pady=20)
        
        # Get schedule
        rides = self.controller.get_ride_schedule(self.driver.driver_id)
        
        if not rides:
            StyledLabel(card, text="No upcoming rides.", 
                       style='normal', bg=COLORS['white']).pack(pady=50)
        else:
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            columns = ('Booking ID', 'Customer', 'Phone', 'Pickup', 'Date & Time')
            table = DataTable(table_frame, columns=columns, height=15)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for ride in rides:
                data.append((
                    ride['booking_id'],
                    ride['customer_name'],
                    ride['customer_phone'],
                    ride['pick_up_location'],
                    ride['date_and_time']
                ))
            
            table.insert_data(data)
    
    def show_profile(self):
        """Show driver profile"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="My Profile", style='heading').pack(pady=20)
        
        # Get driver details
        driver = self.controller.get_driver_details(self.driver.driver_id)
        
        if driver:
            info_frame = tk.Frame(card, bg=COLORS['white'])
            info_frame.pack(fill='both', expand=True, padx=20, pady=20)
            
            details = [
                ("Name:", driver['name']),
                ("Phone:", driver['phone']),
                ("Email:", driver['email']),
                ("License Number:", driver['license_num']),
                ("Status:", driver['status']),
            ]
            
            if driver.get('vehicle_type'):
                details.extend([
                    ("", ""),  # Spacer
                    ("Vehicle Type:", driver['vehicle_type']),
                    ("Vehicle Number:", driver['vehicle_num']),
                    ("Model:", driver['model']),
                    ("Capacity:", f"{driver['capacity']} passengers"),
                ])
            
            for i, (label, value) in enumerate(details):
                if label:  # Skip spacer
                    StyledLabel(info_frame, text=label, style='subheading', 
                               bg=COLORS['white'], anchor='w').grid(row=i, column=0, 
                                                                   sticky='w', pady=10, padx=10)
                    StyledLabel(info_frame, text=value, style='normal', 
                               bg=COLORS['white'], anchor='w').grid(row=i, column=1, 
                                                                   sticky='w', pady=10, padx=10)
    
    def logout(self):
        """Logout driver"""
        if MessageBox.ask_confirmation(self, "Logout", "Are you sure you want to logout?"):
            self.app.show_login_screen()