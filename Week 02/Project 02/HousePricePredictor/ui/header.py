import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from datetime import datetime

class Header(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, padding=15, bootstyle="primary", **kwargs)
        
        # Left side - Application Title
        self.title_lbl = ttk.Label(
            self, 
            text="House Price Predictor (v3)", 
            font=("Helvetica", 18, "bold"), 
            bootstyle="inverse-primary"
        )
        self.title_lbl.pack(side=LEFT)
        
        # Right side - Container for Date/Time & Profile
        right_frame = ttk.Frame(self, bootstyle="primary")
        right_frame.pack(side=RIGHT)
        
        # Date & Time display
        self.datetime_lbl = ttk.Label(
            right_frame, 
            text="", 
            font=("Helvetica", 12), 
            bootstyle="inverse-primary"
        )
        self.datetime_lbl.pack(side=LEFT, padx=(0, 20))
        
        # Small user/profile placeholder
        self.profile_lbl = ttk.Label(
            right_frame, 
            text="👤 Admin User", 
            font=("Helvetica", 12), 
            bootstyle="inverse-primary"
        )
        self.profile_lbl.pack(side=LEFT)
        
        # Start time update loop
        self.update_datetime()
        
    def update_datetime(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.datetime_lbl.configure(text=now)
        self.after(1000, self.update_datetime)
