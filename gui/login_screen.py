"""
Login and Registration Screen
Entry point for all user types
"""

import tkinter as tk
from gui.styles import COLORS, FONTS
from gui.widgets import StyledButton, StyledEntry, StyledLabel, Card, MessageBox
from controllers.auth_controller import AuthController
from utils.validators import Validator


class LoginScreen(tk.Frame):
    """Main login screen with user type selection"""
    
    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS['bg'])
        self.app = app
        self.auth_controller = AuthController()
        self.validator = Validator()
        
        self.pack(fill='both', expand=True)
        self.create_widgets()
    
    def create_widgets(self):
        """Create login screen widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['primary'], height=100)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        header_content = tk.Frame(header, bg=COLORS['primary'])
        header_content.pack(expand=True)
        
        title_label = StyledLabel(header_content, 
                                 text="🚕 Taxi Booking System", 
                                 style='title',
                                 font=('Segoe UI', 28, 'bold'))
        title_label.pack(pady=10)
        
        subtitle_label = StyledLabel(header_content,
                                    text="Professional Ride Management Solution",
                                    style='normal',
                                    bg=COLORS['primary'],
                                    fg=COLORS['white'],
                                    font=FONTS['normal'])
        subtitle_label.pack()
        
        # Main content
        content = tk.Frame(self, bg=COLORS['bg'])
        content.pack(fill='both', expand=True, pady=50)
        
        # Login card
        card = Card(content, width=450, height=400)
        card.pack(pady=20, padx=20)
        card.pack_propagate(False)
        
        StyledLabel(card, text="Select User Type", 
                   style='heading').pack(pady=30)
        
        # User type buttons with icons
        button_frame = tk.Frame(card, bg=COLORS['white'])
        button_frame.pack(fill='both', expand=True, padx=20)
        
        StyledButton(button_frame, 
                    text="👤 Customer Login/Register", 
                    command=self.show_customer_login,
                    style='primary', 
                    width=30).pack(pady=15)
        
        StyledButton(button_frame, 
                    text="🚗 Driver Login", 
                    command=self.show_driver_login,
                    style='secondary', 
                    width=30).pack(pady=15)
        
        StyledButton(button_frame, 
                    text="👨‍💼 Administrator Login", 
                    command=self.show_admin_login,
                    style='success', 
                    width=30).pack(pady=15)
        
        # Footer
        footer = tk.Frame(self, bg=COLORS['bg'], height=60)
        footer.pack(side='bottom', fill='x')
        footer.pack_propagate(False)
        
        StyledLabel(footer, 
                   text="Version 1.0.0 | © 2024 Taxi Booking System | All Rights Reserved", 
                   font=FONTS['small']).pack(pady=15)
    
    def show_customer_login(self):
        """Show customer login/register window"""
        CustomerLoginWindow(self.app.root, self.app)
    
    def show_driver_login(self):
        """Show driver login window"""
        DriverLoginWindow(self.app.root, self.app)
    
    def show_admin_login(self):
        """Show admin login window"""
        AdminLoginWindow(self.app.root, self.app)


class CustomerLoginWindow(tk.Toplevel):
    """Customer login/register window"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.auth_controller = AuthController()
        self.validator = Validator()
        
        self.title("Customer Portal")
        self.geometry("550x650")
        self.configure(bg=COLORS['bg'])
        self.resizable(False, False)
        
        # Center window
        self.center_window()
        
        # Make window modal
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
    
    def center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Create login widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['primary'], height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        StyledLabel(header, text="Customer Portal", 
                   style='title', 
                   font=FONTS['heading']).pack(expand=True)
        
        # Tab selection
        tab_frame = tk.Frame(self, bg=COLORS['bg'])
        tab_frame.pack(fill='x', pady=20, padx=20)
        
        self.current_tab = 'login'
        
        self.login_tab_btn = StyledButton(tab_frame, 
                                         text="Login", 
                                         command=self.show_login_form,
                                         style='primary', 
                                         width=18)
        self.login_tab_btn.pack(side='left', padx=5)
        
        self.register_tab_btn = StyledButton(tab_frame, 
                                            text="Register", 
                                            command=self.show_register_form,
                                            style='secondary', 
                                            width=18)
        self.register_tab_btn.pack(side='left', padx=5)
        
        # Content frame
        self.content_frame = tk.Frame(self, bg=COLORS['bg'])
        self.content_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Show login form by default
        self.show_login_form()
    
    def show_login_form(self):
        """Show login form"""
        self.current_tab = 'login'
        
        # Clear content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Update tab buttons
        self.login_tab_btn.config(style='primary')
        self.register_tab_btn.config(style='secondary')
        
        card = Card(self.content_frame)
        card.pack(fill='both', expand=True)
        
        StyledLabel(card, text="Login to Your Account", 
                   style='subheading').pack(pady=20)
        
        # Form fields
        form_frame = tk.Frame(card, bg=COLORS['white'])
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Username
        StyledLabel(form_frame, text="Username:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(10, 5))
        self.username_entry = StyledEntry(form_frame, width=35)
        self.username_entry.pack(fill='x', pady=(0, 15))
        self.username_entry.focus()
        
        # Password
        StyledLabel(form_frame, text="Password:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(10, 5))
        self.password_entry = StyledEntry(form_frame, show='●', width=35)
        self.password_entry.pack(fill='x', pady=(0, 20))
        
        # Bind Enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Login button
        StyledButton(card, text="Login", 
                    command=self.login,
                    style='success', 
                    width=25).pack(pady=20)
    
    def show_register_form(self):
        """Show registration form"""
        self.current_tab = 'register'
        
        # Clear content
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        # Update tab buttons
        self.login_tab_btn.config(style='secondary')
        self.register_tab_btn.config(style='primary')
        
        # Scrollable card for registration form
        from gui.widgets import ScrollableFrame
        scroll_frame = ScrollableFrame(self.content_frame)
        scroll_frame.pack(fill='both', expand=True)
        
        card = Card(scroll_frame.scrollable_frame)
        card.pack(fill='both', expand=True, pady=10)
        
        StyledLabel(card, text="Create New Account", 
                   style='subheading').pack(pady=20)
        
        # Form fields
        form_frame = tk.Frame(card, bg=COLORS['white'])
        form_frame.pack(fill='x', padx=20, pady=10)
        
        fields = [
            ('Username:', 'username', False),
            ('Password:', 'password', True),
            ('Full Name:', 'name', False),
            ('Address:', 'address', False),
            ('Phone Number (10 digits):', 'phone', False),
            ('Email:', 'email', False),
        ]
        
        self.register_entries = {}
        
        for label_text, field_name, is_password in fields:
            StyledLabel(form_frame, text=label_text, 
                       style='normal', bg=COLORS['white']).pack(anchor='w', pady=(10, 5))
            
            if is_password:
                entry = StyledEntry(form_frame, show='●', width=35)
            else:
                entry = StyledEntry(form_frame, width=35)
            
            entry.pack(fill='x', pady=(0, 10))
            self.register_entries[field_name] = entry
        
        # Register button
        StyledButton(card, text="Create Account", 
                    command=self.register,
                    style='success', 
                    width=25).pack(pady=20)
    
    def login(self):
        """Handle customer login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            MessageBox.show_error(self, "Error", "Please enter both username and password")
            return
        
        customer = self.auth_controller.login_customer(username, password)
        
        if customer:
            MessageBox.show_success(self, "Success", f"Welcome back, {customer.name}!")
            self.destroy()
            self.app.show_customer_dashboard(customer)
        else:
            MessageBox.show_error(self, "Login Failed", "Invalid username or password")
    
    def register(self):
        """Handle customer registration"""
        # Get form data
        customer_data = {}
        for key, entry in self.register_entries.items():
            value = entry.get().strip()
            if not value:
                MessageBox.show_error(self, "Validation Error", f"{key.title()} is required")
                return
            customer_data[key] = value
        
        # Validate username
        is_valid, message = self.validator.validate_username(customer_data['username'])
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        # Validate password
        is_valid, message = self.validator.validate_password(customer_data['password'])
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        # Validate phone
        is_valid, message = self.validator.validate_phone(customer_data['phone'])
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        # Validate email
        is_valid, message = self.validator.validate_email(customer_data['email'])
        if not is_valid:
            MessageBox.show_error(self, "Validation Error", message)
            return
        
        # Register customer
        success, message = self.auth_controller.register_customer(customer_data)
        
        if success:
            MessageBox.show_success(self, "Registration Successful", 
                                   "Account created successfully! You can now login.")
            self.show_login_form()
        else:
            MessageBox.show_error(self, "Registration Failed", message)


class DriverLoginWindow(tk.Toplevel):
    """Driver login window"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.auth_controller = AuthController()
        
        self.title("Driver Portal")
        self.geometry("450x450")
        self.configure(bg=COLORS['bg'])
        self.resizable(False, False)
        
        # Center and make modal
        self.center_window()
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
    
    def center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Create login widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['secondary'], height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        StyledLabel(header, text="Driver Portal", 
                   style='title', 
                   bg=COLORS['secondary'],
                   font=FONTS['heading']).pack(expand=True)
        
        # Login form
        card = Card(self)
        card.pack(fill='both', expand=True, padx=30, pady=30)
        
        StyledLabel(card, text="Driver Login", 
                   style='subheading').pack(pady=25)
        
        # Username
        StyledLabel(card, text="Username:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(15, 5))
        self.username_entry = StyledEntry(card, width=30)
        self.username_entry.pack(fill='x', pady=(0, 15))
        self.username_entry.focus()
        
        # Password
        StyledLabel(card, text="Password:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(10, 5))
        self.password_entry = StyledEntry(card, show='●', width=30)
        self.password_entry.pack(fill='x', pady=(0, 25))
        
        # Bind Enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Login button
        StyledButton(card, text="Login", 
                    command=self.login,
                    style='success', 
                    width=25).pack(pady=15)
        
        # Info label
        info_frame = tk.Frame(card, bg=COLORS['white'])
        info_frame.pack(pady=15)
        
        StyledLabel(info_frame, 
                   text="Default credentials: driver1 / driver123",
                   font=FONTS['small'],
                   fg=COLORS['text_light'],
                   bg=COLORS['white']).pack()
    
    def login(self):
        """Handle driver login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            MessageBox.show_error(self, "Error", "Please enter both username and password")
            return
        
        driver = self.auth_controller.login_driver(username, password)
        
        if driver:
            MessageBox.show_success(self, "Success", f"Welcome, {driver.name}!")
            self.destroy()
            self.app.show_driver_dashboard(driver)
        else:
            MessageBox.show_error(self, "Login Failed", "Invalid username or password")


class AdminLoginWindow(tk.Toplevel):
    """Admin login window"""
    
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.auth_controller = AuthController()
        
        self.title("Admin Portal")
        self.geometry("450x450")
        self.configure(bg=COLORS['bg'])
        self.resizable(False, False)
        
        # Center and make modal
        self.center_window()
        self.transient(parent)
        self.grab_set()
        
        self.create_widgets()
    
    def center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Create login widgets"""
        # Header
        header = tk.Frame(self, bg=COLORS['success'], height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        StyledLabel(header, text="Administrator Portal", 
                   style='title', 
                   bg=COLORS['success'],
                   font=FONTS['heading']).pack(expand=True)
        
        # Login form
        card = Card(self)
        card.pack(fill='both', expand=True, padx=30, pady=30)
        
        StyledLabel(card, text="Admin Login", 
                   style='subheading').pack(pady=25)
        
        # Username
        StyledLabel(card, text="Username:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(15, 5))
        self.username_entry = StyledEntry(card, width=30)
        self.username_entry.pack(fill='x', pady=(0, 15))
        self.username_entry.focus()
        
        # Password
        StyledLabel(card, text="Password:", 
                   style='normal', bg=COLORS['white']).pack(anchor='w', pady=(10, 5))
        self.password_entry = StyledEntry(card, show='●', width=30)
        self.password_entry.pack(fill='x', pady=(0, 25))
        
        # Bind Enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Login button
        StyledButton(card, text="Login", 
                    command=self.login,
                    style='success', 
                    width=25).pack(pady=15)
        
        # Info label
        info_frame = tk.Frame(card, bg=COLORS['white'])
        info_frame.pack(pady=15)
        
        StyledLabel(info_frame, 
                   text="Default credentials: admin / admin123",
                   font=FONTS['small'],
                   fg=COLORS['text_light'],
                   bg=COLORS['white']).pack()
    
    def login(self):
        """Handle admin login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            MessageBox.show_error(self, "Error", "Please enter both username and password")
            return
        
        admin = self.auth_controller.login_admin(username, password)
        
        if admin:
            MessageBox.show_success(self, "Success", f"Welcome, {admin.name}!")
            self.destroy()
            self.app.show_admin_dashboard(admin)
        else:
            MessageBox.show_error(self, "Login Failed", "Invalid username or password")