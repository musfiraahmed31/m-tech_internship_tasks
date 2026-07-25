import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class LoadingManager:
    _instance = None
    
    def __init__(self, root):
        self.root = root
        self.top = None
        
    @classmethod
    def get_instance(cls, root=None):
        if cls._instance is None and root is not None:
            cls._instance = cls(root)
        return cls._instance
        
    def show(self, title="Processing", message="Please wait..."):
        if self.top is not None:
            self.hide()
            
        self.top = ttk.Toplevel(self.root)
        self.top.title(title)
        self.top.geometry("300x120")
        self.top.resizable(False, False)
        self.top.transient(self.root)
        self.top.grab_set() # Block interactions
        
        # Center the window
        self.top.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 150
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 60
        self.top.geometry(f"+{x}+{y}")
        
        frame = ttk.Frame(self.top, padding=20)
        frame.pack(fill=BOTH, expand=True)
        
        self.lbl = ttk.Label(frame, text=message, font=("Helvetica", 10))
        self.lbl.pack(pady=(0, 10))
        
        self.progress = ttk.Progressbar(frame, mode="indeterminate", bootstyle="primary")
        self.progress.pack(fill=X)
        self.progress.start(10)
        
        self.top.update()
        
    def hide(self):
        if self.top is not None:
            self.progress.stop()
            self.top.grab_release()
            self.top.destroy()
            self.top = None
