import time
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class StatusBar(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bootstyle="secondary", padding=5, **kwargs)
        
        # Left section
        self.lbl_status = ttk.Label(self, text="Ready", bootstyle="inverse-secondary")
        self.lbl_status.pack(side=LEFT, padx=10)
        
        self.lbl_page = ttk.Label(self, text="Page: Dashboard", bootstyle="inverse-secondary")
        self.lbl_page.pack(side=LEFT, padx=10)
        
        # Right section
        self.lbl_time = ttk.Label(self, text="", bootstyle="inverse-secondary")
        self.lbl_time.pack(side=RIGHT, padx=10)
        
        self.lbl_user = ttk.Label(self, text="User: Admin", bootstyle="inverse-secondary")
        self.lbl_user.pack(side=RIGHT, padx=10)
        
        self.lbl_version = ttk.Label(self, text="House Price Predictor v3.0", bootstyle="inverse-secondary")
        self.lbl_version.pack(side=RIGHT, padx=10)
        
        self._update_clock()
        
    def _update_clock(self):
        current_time = time.strftime("%Y-%m-%d %H:%M:%S")
        self.lbl_time.config(text=current_time)
        self.after(1000, self._update_clock)
        
    def update_status(self, text):
        self.lbl_status.config(text=text)
        
    def update_page(self, page_name):
        self.lbl_page.config(text=f"Page: {page_name}")
