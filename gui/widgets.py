"""
Custom Tkinter Widgets
Reusable GUI components with consistent styling
"""

import tkinter as tk
from tkinter import ttk, messagebox
from gui.styles import COLORS, FONTS, ENTRY_STYLE, BUTTON_STYLE


class StyledButton(tk.Button):
    """Custom styled button with hover effects"""
    
    def __init__(self, parent, text, command=None, style='primary', **kwargs):
        # Get base style configuration
        button_config = BUTTON_STYLE.get(style, BUTTON_STYLE['primary']).copy()
        
        # Update with custom kwargs
        button_config.update(kwargs)
        
        # Initialize button
        super().__init__(parent, text=text, command=command, **button_config)
        
        # Store colors for hover effect
        self.bg_color = button_config['bg']
        self.active_bg = button_config['activebackground']
        
        # Bind hover events
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
    
    def _on_enter(self, event):
        """Handle mouse enter"""
        self.config(bg=self.active_bg)
    
    def _on_leave(self, event):
        """Handle mouse leave"""
        self.config(bg=self.bg_color)


class StyledEntry(tk.Entry):
    """Custom styled entry field with validation"""
    
    def __init__(self, parent, placeholder=None, **kwargs):
        # Get base style configuration
        entry_config = ENTRY_STYLE.copy()
        entry_config.update(kwargs)
        
        # Initialize entry
        super().__init__(parent, **entry_config)
        
        # Placeholder functionality
        self.placeholder = placeholder
        self.placeholder_color = COLORS['text_light']
        self.normal_color = COLORS['text']
        
        if placeholder:
            self.insert(0, placeholder)
            self.config(fg=self.placeholder_color)
            self.bind('<FocusIn>', self._on_focus_in)
            self.bind('<FocusOut>', self._on_focus_out)
    
    def _on_focus_in(self, event):
        """Handle focus in event"""
        if self.get() == self.placeholder:
            self.delete(0, tk.END)
            self.config(fg=self.normal_color)
    
    def _on_focus_out(self, event):
        """Handle focus out event"""
        if not self.get():
            self.insert(0, self.placeholder)
            self.config(fg=self.placeholder_color)
    
    def get_value(self):
        """Get entry value (excluding placeholder)"""
        value = self.get()
        return value if value != self.placeholder else ""


class StyledLabel(tk.Label):
    """Custom styled label"""
    
    def __init__(self, parent, text, style='normal', **kwargs):
        from gui.styles import LABEL_STYLE
        
        # Get base style configuration
        label_config = LABEL_STYLE.get(style, LABEL_STYLE['normal']).copy()
        label_config.update(kwargs)
        
        # Initialize label
        super().__init__(parent, text=text, **label_config)


class Card(tk.Frame):
    """Card container widget for content grouping"""
    
    def __init__(self, parent, **kwargs):
        from gui.styles import CARD_STYLE
        
        # Get base card style
        card_config = CARD_STYLE.copy()
        card_config.update(kwargs)
        
        # Initialize frame
        super().__init__(parent, **card_config)


class DataTable(ttk.Treeview):
    """Custom data table widget with styling"""
    
    def __init__(self, parent, columns, column_widths=None, **kwargs):
        # Initialize treeview
        super().__init__(parent, columns=columns, show='headings', 
                        selectmode='browse', **kwargs)
        
        # Configure style
        self._configure_style()
        
        # Configure columns
        self._configure_columns(columns, column_widths)
        
        # Add scrollbars
        self._add_scrollbars(parent)
        
        # Bind selection event
        self.bind('<<TreeviewSelect>>', self._on_select)
        self.selected_item = None
    
    def _configure_style(self):
        """Configure treeview style"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Treeview style
        style.configure("Treeview",
                       background=COLORS['white'],
                       foreground=COLORS['text'],
                       rowheight=30,
                       fieldbackground=COLORS['white'],
                       font=FONTS['table'],
                       borderwidth=0)
        
        # Treeview heading style
        style.configure("Treeview.Heading",
                       background=COLORS['primary'],
                       foreground=COLORS['white'],
                       font=FONTS['subheading'],
                       borderwidth=0,
                       relief='flat')
        
        # Selected row style
        style.map('Treeview',
                 background=[('selected', COLORS['secondary'])],
                 foreground=[('selected', COLORS['white'])])
    
    def _configure_columns(self, columns, column_widths):
        """Configure table columns"""
        default_width = 150
        
        for i, col in enumerate(columns):
            # Set heading
            self.heading(col, text=col, anchor='center')
            
            # Set column width
            if column_widths and i < len(column_widths):
                width = column_widths[i]
            else:
                width = default_width
            
            self.column(col, anchor='center', width=width, minwidth=100)
    
    def _add_scrollbars(self, parent):
        """Add scrollbars to table"""
        # Vertical scrollbar
        vsb = ttk.Scrollbar(parent, orient='vertical', command=self.yview)
        self.configure(yscrollcommand=vsb.set)
        vsb.pack(side='right', fill='y')
        
        # Horizontal scrollbar
        hsb = ttk.Scrollbar(parent, orient='horizontal', command=self.xview)
        self.configure(xscrollcommand=hsb.set)
        hsb.pack(side='bottom', fill='x')
    
    def _on_select(self, event):
        """Handle row selection"""
        selection = self.selection()
        if selection:
            self.selected_item = selection[0]
    
    def insert_data(self, data):
        """Insert data into table"""
        # Clear existing data
        self.clear_data()
        
        # Insert new data
        for row in data:
            self.insert('', 'end', values=row)
    
    def clear_data(self):
        """Clear all data from table"""
        for item in self.get_children():
            self.delete(item)
    
    def get_selected_values(self):
        """Get values of selected row"""
        if self.selected_item:
            return self.item(self.selected_item)['values']
        return None


class ScrollableFrame(tk.Frame):
    """Scrollable frame widget for long content"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Create canvas and scrollbar
        self.canvas = tk.Canvas(self, bg=COLORS['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=COLORS['bg'])
        
        # Configure scrolling
        self.scrollable_frame.bind(
            '<Configure>',
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        )
        
        # Create window in canvas
        self.canvas_frame = self.canvas.create_window(
            (0, 0), 
            window=self.scrollable_frame, 
            anchor='nw'
        )
        
        # Configure canvas scrolling
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack widgets
        self.canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind canvas resize
        self.canvas.bind('<Configure>', self._on_canvas_configure)
        
        # Bind mouse wheel
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _on_canvas_configure(self, event):
        """Handle canvas resize"""
        self.canvas.itemconfig(self.canvas_frame, width=event.width)
    
    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")


class StatusBadge(tk.Label):
    """Status badge widget for displaying booking status"""
    
    def __init__(self, parent, status, **kwargs):
        from gui.styles import STATUS_COLORS
        
        # Get status color
        bg_color = STATUS_COLORS.get(status.lower(), COLORS['light'])
        
        # Configure badge
        badge_config = {
            'text': status.upper(),
            'bg': bg_color,
            'fg': COLORS['white'],
            'font': FONTS['small'],
            'padx': 10,
            'pady': 5,
            'relief': 'flat',
        }
        badge_config.update(kwargs)
        
        super().__init__(parent, **badge_config)


class MessageBox:
    """Custom message box wrapper"""
    
    @staticmethod
    def show_info(parent, title, message):
        """Show information message"""
        return messagebox.showinfo(title, message, parent=parent)
    
    @staticmethod
    def show_error(parent, title, message):
        """Show error message"""
        return messagebox.showerror(title, message, parent=parent)
    
    @staticmethod
    def show_success(parent, title, message):
        """Show success message"""
        return messagebox.showinfo(title, message, parent=parent)
    
    @staticmethod
    def show_warning(parent, title, message):
        """Show warning message"""
        return messagebox.showwarning(title, message, parent=parent)
    
    @staticmethod
    def ask_confirmation(parent, title, message):
        """Ask for confirmation"""
        return messagebox.askyesno(title, message, parent=parent)
    
    @staticmethod
    def ask_question(parent, title, message):
        """Ask a question"""
        return messagebox.askquestion(title, message, parent=parent)


class LoadingSpinner(tk.Frame):
    """Loading spinner widget"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS['bg'], **kwargs)
        
        self.label = StyledLabel(self, text="Loading...", style='normal')
        self.label.pack(pady=20)
        
        self.is_running = False
        self.dots = 0
    
    def start(self):
        """Start loading animation"""
        self.is_running = True
        self._animate()
    
    def stop(self):
        """Stop loading animation"""
        self.is_running = False
    
    def _animate(self):
        """Animate loading dots"""
        if self.is_running:
            self.dots = (self.dots + 1) % 4
            text = "Loading" + "." * self.dots
            self.label.config(text=text)
            self.after(500, self._animate)


class SearchBar(tk.Frame):
    """Search bar widget"""
    
    def __init__(self, parent, on_search, **kwargs):
        super().__init__(parent, bg=COLORS['bg'], **kwargs)
        
        self.on_search = on_search
        
        # Search entry
        self.search_entry = StyledEntry(self, placeholder="Search...", width=30)
        self.search_entry.pack(side='left', padx=5)
        
        # Search button
        self.search_btn = StyledButton(self, text="🔍 Search", 
                                      command=self._do_search,
                                      style='secondary')
        self.search_btn.pack(side='left', padx=5)
        
        # Bind enter key
        self.search_entry.bind('<Return>', lambda e: self._do_search())
    
    def _do_search(self):
        """Execute search"""
        query = self.search_entry.get_value()
        if self.on_search:
            self.on_search(query)