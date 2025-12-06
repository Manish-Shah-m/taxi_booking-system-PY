"""
GUI Styling and Theme Configuration
Defines color palette, fonts, and component styles
"""

# Color Palette - Modern flat design
COLORS = {
    # Primary Colors
    'primary': '#2C3E50',          # Dark blue-gray (main brand color)
    'secondary': '#3498DB',        # Blue (secondary actions)
    'success': '#27AE60',          # Green (success states)
    'danger': '#E74C3C',           # Red (danger/delete)
    'warning': '#F39C12',          # Orange (warnings)
    'info': '#16A085',             # Teal (information)
    
    # Neutral Colors
    'light': '#ECF0F1',            # Light gray
    'dark': '#34495E',             # Dark gray
    'white': '#FFFFFF',            # White
    'black': '#000000',            # Black
    
    # Text Colors
    'text': '#2C3E50',             # Main text
    'text_light': '#7F8C8D',       # Secondary text
    'text_white': '#FFFFFF',       # White text
    
    # Background Colors
    'bg': '#F5F6FA',               # Main background
    'bg_dark': '#2C3E50',          # Dark background
    'bg_card': '#FFFFFF',          # Card background
    
    # Interactive States
    'hover': '#5DADE2',            # Hover state
    'active': '#2980B9',           # Active state
    'disabled': '#BDC3C7',         # Disabled state
    
    # Status Colors
    'status_pending': '#F39C12',   # Pending status
    'status_confirmed': '#3498DB', # Confirmed status
    'status_completed': '#27AE60', # Completed status
    'status_cancelled': '#E74C3C', # Cancelled status
}

# Font Configurations
FONTS = {
    'title': ('Segoe UI', 24, 'bold'),
    'heading': ('Segoe UI', 18, 'bold'),
    'subheading': ('Segoe UI', 14, 'bold'),
    'normal': ('Segoe UI', 11),
    'small': ('Segoe UI', 9),
    'button': ('Segoe UI', 11, 'bold'),
    'table': ('Segoe UI', 10),
}

# Button Styles
BUTTON_STYLE = {
    'primary': {
        'bg': COLORS['primary'],
        'fg': COLORS['white'],
        'activebackground': COLORS['dark'],
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
    'secondary': {
        'bg': COLORS['secondary'],
        'fg': COLORS['white'],
        'activebackground': COLORS['active'],
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
    'success': {
        'bg': COLORS['success'],
        'fg': COLORS['white'],
        'activebackground': '#229954',
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
    'danger': {
        'bg': COLORS['danger'],
        'fg': COLORS['white'],
        'activebackground': '#C0392B',
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
    'warning': {
        'bg': COLORS['warning'],
        'fg': COLORS['white'],
        'activebackground': '#D68910',
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
    'info': {
        'bg': COLORS['info'],
        'fg': COLORS['white'],
        'activebackground': '#138D75',
        'activeforeground': COLORS['white'],
        'font': FONTS['button'],
        'relief': 'flat',
        'cursor': 'hand2',
        'padx': 20,
        'pady': 10,
        'borderwidth': 0,
    },
}

# Entry/Input Field Styles
ENTRY_STYLE = {
    'font': FONTS['normal'],
    'relief': 'solid',
    'borderwidth': 1,
    'highlightthickness': 2,
    'highlightcolor': COLORS['secondary'],
    'highlightbackground': COLORS['light'],
    'insertbackground': COLORS['text'],
}

# Label Styles
LABEL_STYLE = {
    'normal': {
        'font': FONTS['normal'],
        'bg': COLORS['bg'],
        'fg': COLORS['text'],
    },
    'heading': {
        'font': FONTS['heading'],
        'bg': COLORS['bg'],
        'fg': COLORS['primary'],
    },
    'subheading': {
        'font': FONTS['subheading'],
        'bg': COLORS['bg'],
        'fg': COLORS['primary'],
    },
    'title': {
        'font': FONTS['title'],
        'bg': COLORS['primary'],
        'fg': COLORS['white'],
    },
}

# Frame Styles
FRAME_STYLE = {
    'bg': COLORS['bg'],
    'relief': 'flat',
}

CARD_STYLE = {
    'bg': COLORS['white'],
    'relief': 'solid',
    'borderwidth': 1,
    'padx': 20,
    'pady': 20,
}

# Window Configuration
WINDOW_CONFIG = {
    'bg': COLORS['bg'],
    'padx': 10,
    'pady': 10,
}

# Status Badge Colors
STATUS_COLORS = {
    'pending': COLORS['status_pending'],
    'confirmed': COLORS['status_confirmed'],
    'completed': COLORS['status_completed'],
    'cancelled': COLORS['status_cancelled'],
}