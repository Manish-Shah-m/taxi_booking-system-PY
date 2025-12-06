"""
Customer Dashboard GUI
Complete interface for customer operations
"""

import tkinter as tk
from tkinter import ttk
from gui.styles import COLORS, FONTS
from gui.widgets import (StyledButton, StyledEntry, StyledLabel, 
                         Card, DataTable, MessageBox, ScrollableFrame, StatusBadge)
from controllers.customer_controller import CustomerController
from utils.validators import Validator
from datetime import datetime


class CustomerDashboard(tk.Frame):
    """Customer dashboard with full functionality"""
    
    def __init__(self, parent, app, customer):
        super().__init__(parent, bg=COLORS['bg'])
        self.app = app
        self.customer = customer
        self.controller = CustomerController()
        self.validator = Validator()
        
        self.pack(fill='both', expand=True)
        self.create_widgets()
    
    def create_widgets(self):
        """Create dashboard widgets"""
        # Header with user info and logout
        self.create_header()
        
        # Sidebar navigation
        self.create_sidebar()
        
        # Main content area
        self.content_frame = tk.Frame(self, bg=COLORS['bg'])
        self.content_frame.pack(side='right', fill='both', expand=True)
        
        # Show default view (My Bookings)
        self.show_my_bookings()
    
    def create_header(self):
        """Create header section"""
        header = tk.Frame(self, bg=COLORS['primary'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(fill='both', expand=True, padx=20)
        
        # Left side - Welcome message
        left_frame = tk.Frame(header_content, bg=COLORS['primary'])
        left_frame.pack(side='left', fill='y')
        
        StyledLabel(left_frame, 
                   text=f"Welcome back, {self.customer.name}!", 
                   style='title', 
                   font=('Segoe UI', 18, 'bold')).pack(anchor='w', pady=(10, 0))
        
        StyledLabel(left_frame,
                   text=f"Email: {self.customer.email} | Phone: {self.customer.phone}",
                   style='normal',
                   bg=COLORS['primary'],
                   fg=COLORS['white'],
                   font=FONTS['small']).pack(anchor='w', pady=(5, 0))
        
        # Right side - Logout button
        right_frame = tk.Frame(header_content, bg=COLORS['primary'])
        right_frame.pack(side='right', fill='y')
        
        StyledButton(right_frame, 
                    text="🚪 Logout", 
                    command=self.logout, 
                    style='danger',
                    width=12).pack(pady=20)
    
    def create_sidebar(self):
        """Create sidebar navigation"""
        sidebar = tk.Frame(self, bg=COLORS['dark'], width=250)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        # Sidebar header
        StyledLabel(sidebar, 
                   text="📋 Navigation", 
                   style='heading', 
                   bg=COLORS['dark'], 
                   fg=COLORS['white'],
                   font=FONTS['subheading']).pack(pady=20)
        
        # Menu items
        menu_items = [
            ("📝 Book New Taxi", self.show_book_taxi, 'primary'),
            ("📋 My Bookings", self.show_my_bookings, 'secondary'),
            ("✏️ Update Booking", self.show_update_booking, 'warning'),
            ("❌ Cancel Booking", self.show_cancel_booking, 'danger'),
            ("👤 My Profile", self.show_profile, 'info'),
        ]
        
        self.menu_buttons = []
        
        for text, command, style in menu_items:
            btn = tk.Button(sidebar, 
                          text=text, 
                          command=command,
                          bg=COLORS['dark'], 
                          fg=COLORS['white'],
                          font=FONTS['normal'], 
                          relief='flat',
                          cursor='hand2', 
                          anchor='w', 
                          padx=25, 
                          pady=18,
                          activebackground=COLORS['primary'],
                          activeforeground=COLORS['white'])
            btn.pack(fill='x', pady=2)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn: b.config(bg=COLORS['primary']))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg=COLORS['dark']))
            
            self.menu_buttons.append(btn)
    
    def clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_book_taxi(self):
        """Show book taxi form"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Page title
        StyledLabel(container, 
                   text="🚕 Book a New Taxi", 
                   style='heading',
                   font=('Segoe UI', 20, 'bold')).pack(pady=(0, 20))
        
        # Booking form card
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, 
                   text="Enter Trip Details", 
                   style='subheading',
                   bg=COLORS['white']).pack(pady=20)
        
        # Form fields in grid layout
        form_frame = tk.Frame(card, bg=COLORS['white'])
        form_frame.pack(fill='both', expand=True, padx=30, pady=20)
        
        # Pickup location
        StyledLabel(form_frame, 
                   text="📍 Pickup Location:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=0, column=0, sticky='w', pady=15, padx=10)
        
        self.pickup_entry = StyledEntry(form_frame, width=40)
        self.pickup_entry.grid(row=0, column=1, pady=15, padx=10, sticky='ew')
        self.pickup_entry.focus()
        
        # Drop-off location
        StyledLabel(form_frame, 
                   text="📍 Drop-off Location:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=1, column=0, sticky='w', pady=15, padx=10)
        
        self.dropoff_entry = StyledEntry(form_frame, width=40)
        self.dropoff_entry.grid(row=1, column=1, pady=15, padx=10, sticky='ew')
        
        # Date
        StyledLabel(form_frame, 
                   text="📅 Date (YYYY-MM-DD):", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=2, column=0, sticky='w', pady=15, padx=10)
        
        date_frame = tk.Frame(form_frame, bg=COLORS['white'])
        date_frame.grid(row=2, column=1, pady=15, padx=10, sticky='ew')
        
        self.date_entry = StyledEntry(date_frame, width=30)
        self.date_entry.pack(side='left', fill='x', expand=True)
        
        # Helper: Set today's date
        today_btn = StyledButton(date_frame, 
                                text="Today", 
                                command=self.set_today_date,
                                style='info')
        today_btn.pack(side='left', padx=(10, 0))
        
        # Time
        StyledLabel(form_frame, 
                   text="🕐 Time (HH:MM):", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=3, column=0, sticky='w', pady=15, padx=10)
        
        self.time_entry = StyledEntry(form_frame, width=40)
        self.time_entry.grid(row=3, column=1, pady=15, padx=10, sticky='ew')
        
        # Example text
        StyledLabel(form_frame,
                   text="Example: 14:30 for 2:30 PM",
                   font=FONTS['small'],
                   fg=COLORS['text_light'],
                   bg=COLORS['white']).grid(row=4, column=1, sticky='w', padx=10)
        
        form_frame.columnconfigure(1, weight=1)
        
        # Action buttons
        button_frame = tk.Frame(card, bg=COLORS['white'])
        button_frame.pack(pady=30)
        
        StyledButton(button_frame, 
                    text="✅ Book Taxi", 
                    command=self.book_taxi,
                    style='success', 
                    width=20).pack(side='left', padx=10)
        
        StyledButton(button_frame, 
                    text="🔄 Clear Form", 
                    command=self.clear_booking_form,
                    style='secondary', 
                    width=20).pack(side='left', padx=10)
    
    def set_today_date(self):
        """Set today's date in date field"""
        today = datetime.now().strftime('%Y-%m-%d')
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, today)
    
    def clear_booking_form(self):
        """Clear booking form fields"""
        self.pickup_entry.delete(0, tk.END)
        self.dropoff_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.pickup_entry.focus()
    
    def book_taxi(self):
        """Handle taxi booking"""
        pickup = self.pickup_entry.get().strip()
        dropoff = self.dropoff_entry.get().strip()
        date = self.date_entry.get().strip()
        time = self.time_entry.get().strip()
        
        # Validate inputs
        if not all([pickup, dropoff, date, time]):
            MessageBox.show_error(self, "Validation Error", "All fields are required")
            return
        
        is_valid, message = self.validator.validate_date(date)
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        is_valid, message = self.validator.validate_time(time)
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        # Create booking
        booking_data = {
            'pickup': pickup,
            'dropoff': dropoff,
            'date': date,
            'time': time
        }
        
        success, message = self.controller.create_booking(
            self.customer.customer_id, 
            booking_data
        )
        
        if success:
            MessageBox.show_success(self, "Booking Successful", message)
            self.clear_booking_form()
            self.show_my_bookings()
        else:
            MessageBox.show_error(self, "Booking Failed", message)
    
    def show_my_bookings(self):
        """Show customer bookings"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Page title
        header_frame = tk.Frame(container, bg=COLORS['bg'])
        header_frame.pack(fill='x', pady=(0, 20))
        
        StyledLabel(header_frame, 
                   text="📋 My Bookings", 
                   style='heading',
                   font=('Segoe UI', 20, 'bold')).pack(side='left')
        
        # Refresh button
        StyledButton(header_frame,
                    text="🔄 Refresh",
                    command=self.show_my_bookings,
                    style='secondary').pack(side='right')
        
        # Get bookings
        bookings = self.controller.get_customer_bookings(self.customer.customer_id)
        
        if not bookings:
            # Empty state
            empty_card = Card(container)
            empty_card.pack(fill='both', expand=True)
            
            empty_frame = tk.Frame(empty_card, bg=COLORS['white'])
            empty_frame.pack(expand=True, pady=100)
            
            StyledLabel(empty_frame, 
                       text="📭", 
                       font=('Segoe UI', 48),
                       bg=COLORS['white']).pack()
            
            StyledLabel(empty_frame, 
                       text="No bookings yet", 
                       style='heading',
                       bg=COLORS['white']).pack(pady=10)
            
            StyledLabel(empty_frame,
                       text="Click 'Book New Taxi' to create your first booking",
                       style='normal',
                       bg=COLORS['white'],
                       fg=COLORS['text_light']).pack()
            
            StyledButton(empty_frame,
                        text="📝 Book Now",
                        command=self.show_book_taxi,
                        style='primary').pack(pady=20)
        else:
            # Bookings table card
            card = Card(container)
            card.pack(fill='both', expand=True)
            
            # Statistics
            stats_frame = tk.Frame(card, bg=COLORS['white'])
            stats_frame.pack(fill='x', padx=20, pady=20)
            
            total_bookings = len(bookings)
            pending = sum(1 for b in bookings if b['status'] == 'pending')
            confirmed = sum(1 for b in bookings if b['status'] == 'confirmed')
            completed = sum(1 for b in bookings if b['status'] == 'completed')
            
            stat_items = [
                ("Total", total_bookings, COLORS['primary']),
                ("Pending", pending, COLORS['warning']),
                ("Confirmed", confirmed, COLORS['info']),
                ("Completed", completed, COLORS['success']),
            ]
            
            for label, value, color in stat_items:
                stat_box = tk.Frame(stats_frame, bg=color, padx=20, pady=10)
                stat_box.pack(side='left', padx=10)
                
                StyledLabel(stat_box, 
                           text=str(value), 
                           font=('Segoe UI', 24, 'bold'),
                           bg=color, 
                           fg=COLORS['white']).pack()
                
                StyledLabel(stat_box, 
                           text=label, 
                           font=FONTS['small'],
                           bg=color, 
                           fg=COLORS['white']).pack()
            
            # Create table
            table_frame = tk.Frame(card, bg=COLORS['white'])
            table_frame.pack(fill='both', expand=True, padx=20, pady=20)
            
            columns = ('ID', 'Pickup', 'Drop-off', 'Date & Time', 'Status', 'Driver', 'Charge')
            column_widths = [60, 150, 150, 150, 100, 120, 80]
            
            table = DataTable(table_frame, columns=columns, 
                            column_widths=column_widths, height=12)
            table.pack(fill='both', expand=True)
            
            # Populate table
            data = []
            for booking in bookings:
                driver = booking['driver_name'] if booking['driver_name'] else 'Not Assigned'
                charge = f"${booking['charge']:.2f}" if booking['charge'] else 'TBD'
                
                data.append((
                    booking['booking_id'],
                    booking['pick_up_location'],
                    booking['drop_location'],
                    booking['date_and_time'],
                    booking['status'].upper(),
                    driver,
                    charge
                ))
            
            table.insert_data(data)
            
            # Action buttons
            action_frame = tk.Frame(card, bg=COLORS['white'])
            action_frame.pack(fill='x', padx=20, pady=20)
            
            StyledLabel(action_frame,
                       text="💡 Tip: Double-click a row to view details",
                       font=FONTS['small'],
                       fg=COLORS['text_light'],
                       bg=COLORS['white']).pack()
    
    def show_update_booking(self):
        """Show update booking form"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Page title
        StyledLabel(container, 
                   text="✏️ Update Booking", 
                   style='heading',
                   font=('Segoe UI', 20, 'bold')).pack(pady=(0, 20))
        
        # Booking selection card
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, 
                   text="Select Booking to Update", 
                   style='subheading',
                   bg=COLORS['white']).pack(pady=20)
        
        # Booking ID selection
        id_frame = tk.Frame(card, bg=COLORS['white'])
        id_frame.pack(pady=20)
        
        StyledLabel(id_frame, 
                   text="Booking ID:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).pack(side='left', padx=10)
        
        self.update_id_entry = StyledEntry(id_frame, width=15)
        self.update_id_entry.pack(side='left', padx=10)
        self.update_id_entry.focus()
        
        StyledButton(id_frame, 
                    text="📥 Load Booking", 
                    command=self.load_booking_for_update,
                    style='secondary').pack(side='left', padx=10)
        
        # Update form container (hidden initially)
        self.update_form_container = tk.Frame(card, bg=COLORS['white'])
        self.update_form_container.pack(fill='both', expand=True, padx=30, pady=20)
    
    def load_booking_for_update(self):
        """Load booking details for update"""
        try:
            booking_id = int(self.update_id_entry.get().strip())
        except ValueError:
            MessageBox.show_error(self, "Error", "Please enter a valid Booking ID")
            return
        
        booking = self.controller.get_booking_by_id(booking_id, self.customer.customer_id)
        
        if not booking:
            MessageBox.show_error(self, "Error", "Booking not found or doesn't belong to you")
            return
        
        if booking['status'] in ['completed', 'cancelled']:
            MessageBox.show_error(self, "Error", 
                                f"Cannot update {booking['status']} booking")
            return
        
        # Clear and create form
        for widget in self.update_form_container.winfo_children():
            widget.destroy()
        
        # Current booking info
        info_frame = tk.Frame(self.update_form_container, bg=COLORS['light'], 
                            relief='solid', borderwidth=1)
        info_frame.pack(fill='x', pady=(0, 20), padx=10, ipady=10)
        
        StyledLabel(info_frame,
                   text=f"📋 Current Booking #{booking_id}",
                   style='subheading',
                   bg=COLORS['light']).pack(pady=5)
        
        current_info = f"From: {booking['pick_up_location']} → To: {booking['drop_location']}"
        StyledLabel(info_frame,
                   text=current_info,
                   style='normal',
                   bg=COLORS['light'],
                   font=FONTS['small']).pack()
        
        # Update form
        form_frame = tk.Frame(self.update_form_container, bg=COLORS['white'])
        form_frame.pack(fill='both', expand=True)
        
        # Pickup
        StyledLabel(form_frame, 
                   text="📍 New Pickup Location:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=0, column=0, sticky='w', pady=15, padx=10)
        
        self.update_pickup_entry = StyledEntry(form_frame, width=40)
        self.update_pickup_entry.insert(0, booking['pick_up_location'])
        self.update_pickup_entry.grid(row=0, column=1, pady=15, padx=10, sticky='ew')
        
        # Drop-off
        StyledLabel(form_frame, 
                   text="📍 New Drop-off Location:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=1, column=0, sticky='w', pady=15, padx=10)
        
        self.update_dropoff_entry = StyledEntry(form_frame, width=40)
        self.update_dropoff_entry.insert(0, booking['drop_location'])
        self.update_dropoff_entry.grid(row=1, column=1, pady=15, padx=10, sticky='ew')
        
        # Date
        StyledLabel(form_frame, 
                   text="📅 New Date (YYYY-MM-DD):", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=2, column=0, sticky='w', pady=15, padx=10)
        
        self.update_date_entry = StyledEntry(form_frame, width=40)
        date_str = booking['date_and_time'].split()[0]
        self.update_date_entry.insert(0, date_str)
        self.update_date_entry.grid(row=2, column=1, pady=15, padx=10, sticky='ew')
        
        # Time
        StyledLabel(form_frame, 
                   text="🕐 New Time (HH:MM):", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).grid(row=3, column=0, sticky='w', pady=15, padx=10)
        
        self.update_time_entry = StyledEntry(form_frame, width=40)
        time_str = booking['date_and_time'].split()[1][:5]
        self.update_time_entry.insert(0, time_str)
        self.update_time_entry.grid(row=3, column=1, pady=15, padx=10, sticky='ew')
        
        form_frame.columnconfigure(1, weight=1)
        
        # Update button
        StyledButton(self.update_form_container, 
                    text="✅ Update Booking", 
                    command=lambda: self.update_booking(booking_id),
                    style='success', 
                    width=25).pack(pady=20)
    
    def update_booking(self, booking_id):
        """Update booking"""
        pickup = self.update_pickup_entry.get().strip()
        dropoff = self.update_dropoff_entry.get().strip()
        date = self.update_date_entry.get().strip()
        time = self.update_time_entry.get().strip()
        
        if not all([pickup, dropoff, date, time]):
            MessageBox.show_error(self, "Error", "All fields are required")
            return
        
        # Validate
        is_valid, message = self.validator.validate_date(date)
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        is_valid, message = self.validator.validate_time(time)
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        update_data = {
            'pickup': pickup,
            'dropoff': dropoff,
            'date': date,
            'time': time
        }
        
        success, message = self.controller.update_booking(
            booking_id, self.customer.customer_id, update_data
        )
        
        if success:
            MessageBox.show_success(self, "Success", message)
            self.show_my_bookings()
        else:
            MessageBox.show_error(self, "Error", message)
    
    def show_cancel_booking(self):
        """Show cancel booking form"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Page title
        StyledLabel(container, 
                   text="❌ Cancel Booking", 
                   style='heading',
                   font=('Segoe UI', 20, 'bold')).pack(pady=(0, 20))
        
        # Cancel form card
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, 
                   text="Cancel Your Booking", 
                   style='subheading',
                   bg=COLORS['white']).pack(pady=20)
        
        # Warning message
        warning_frame = tk.Frame(card, bg='#FFF3CD', relief='solid', borderwidth=1)
        warning_frame.pack(fill='x', padx=20, pady=10, ipady=10)
        
        StyledLabel(warning_frame,
                   text="⚠️ Warning: This action cannot be undone!",
                   style='normal',
                   bg='#FFF3CD',
                   fg='#856404',
                   font=FONTS['subheading']).pack()
        
        # Booking ID input
        id_frame = tk.Frame(card, bg=COLORS['white'])
        id_frame.pack(pady=30)
        
        StyledLabel(id_frame, 
                   text="Booking ID to Cancel:", 
                   style='normal', 
                   bg=COLORS['white'],
                   font=FONTS['subheading']).pack(side='left', padx=10)
        
        self.cancel_id_entry = StyledEntry(id_frame, width=15)
        self.cancel_id_entry.pack(side='left', padx=10)
        self.cancel_id_entry.focus()
        
        # Cancel button
        StyledButton(id_frame, 
                    text="❌ Cancel Booking", 
                    command=self.cancel_booking,
                    style='danger').pack(side='left', padx=10)
    
    def cancel_booking(self):
        """Cancel booking"""
        try:
            booking_id = int(self.cancel_id_entry.get().strip())
        except ValueError:
            MessageBox.show_error(self, "Error", "Please enter a valid Booking ID")
            return
        
        # Confirm cancellation
        if MessageBox.ask_confirmation(self, "Confirm Cancellation", 
                                      f"Are you sure you want to cancel booking #{booking_id}?\n\nThis action cannot be undone."):
            success, message = self.controller.cancel_booking(
                booking_id, self.customer.customer_id
            )
            
            if success:
                MessageBox.show_success(self, "Success", message)
                self.cancel_id_entry.delete(0, tk.END)
                self.show_my_bookings()
            else:
                MessageBox.show_error(self, "Error", message)
    
    def show_profile(self):
        """Show customer profile"""
        self.clear_content()
        
        container = tk.Frame(self.content_frame, bg=COLORS['bg'])
        container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Page title
        StyledLabel(container, 
                   text="👤 My Profile", 
                   style='heading',
                   font=('Segoe UI', 20, 'bold')).pack(pady=(0, 20))
        
        # Profile card
        card = Card(container)
        card.pack(fill='both', expand=True)
        
        # Profile header
        profile_header = tk.Frame(card, bg=COLORS['primary'], height=80)
        profile_header.pack(fill='x')
        profile_header.pack_propagate(False)
        
        StyledLabel(profile_header,
                   text="👤",
                   font=('Segoe UI', 36),
                   bg=COLORS['primary'],
                   fg=COLORS['white']).pack(expand=True)
        
        # Profile details
        details_frame = tk.Frame(card, bg=COLORS['white'])
        details_frame.pack(fill='both', expand=True, padx=40, pady=30)
        
        profile_data = [
            ("Full Name", self.customer.name),
            ("Username", self.customer.username),
            ("Email Address", self.customer.email),
            ("Phone Number", self.customer.phone),
            ("Address", self.customer.address),
            ("Customer ID", f"#{self.customer.customer_id}"),
            ("Member Since", str(self.customer.created_at).split()[0] if self.customer.created_at else "N/A"),
        ]
        
        for i, (label, value) in enumerate(profile_data):
            # Label
            StyledLabel(details_frame,
                       text=label + ":",
                       style='normal',
                       bg=COLORS['white'],
                       font=FONTS['subheading']).grid(row=i, column=0, sticky='w', pady=12, padx=10)
            
            # Value
            StyledLabel(details_frame,
                       text=value,
                       style='normal',
                       bg=COLORS['white']).grid(row=i, column=1, sticky='w', pady=12, padx=10)
            
            # Separator line
            if i < len(profile_data) - 1:
                separator = tk.Frame(details_frame, bg=COLORS['light'], height=1)
                separator.grid(row=i, column=0, columnspan=2, sticky='ew', pady=(12, 0))
    
    def logout(self):
        """Logout customer"""
        if MessageBox.ask_confirmation(self, "Confirm Logout", 
                                      "Are you sure you want to logout?"):
            self.app.show_login_screen()