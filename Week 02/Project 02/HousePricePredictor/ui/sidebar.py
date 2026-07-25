import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class Sidebar(ttk.Frame):
    def __init__(self, parent, switch_callback=None, **kwargs):
        super().__init__(parent, bootstyle="dark", padding=15, **kwargs)
        
        self.switch_callback = switch_callback
        
        # Application logo placeholder
        self.logo_lbl = ttk.Label(self, text="🏠", font=("Helvetica", 40), bootstyle="inverse-dark")
        self.logo_lbl.pack(pady=(20, 5))
        
        # Application title
        self.title_lbl = ttk.Label(
            self, 
            text="House Price\nPredictor", 
            font=("Helvetica", 14, "bold"), 
            bootstyle="inverse-dark", 
            justify="center"
        )
        self.title_lbl.pack(pady=(0, 30))
        
        # Navigation buttons
        nav_items = [
            ("Dashboard", "📊"), 
            ("Run Prediction", "💰"), 
            ("Prediction History", "🕒"), 
            ("Logout", "🚪")
        ]
        
        for text, icon in nav_items:
            style = "light-outline" if text != "Logout" else "danger-outline"
            btn = ttk.Button(
                self, 
                text=f"  {icon}  {text}", 
                bootstyle=style, 
                width=20
            )
            btn.pack(pady=5, fill=X)
            
            if text == "Dashboard": self.btn_dashboard = btn
            elif text == "Run Prediction": self.btn_predict = btn
            elif text == "Prediction History": self.btn_history = btn
            elif text == "Logout": self.btn_exit = btn
            
            if text == "Logout":
                btn.configure(command=parent.winfo_toplevel().quit)
            else:
                # Bind the button to switch views
                btn.configure(command=lambda t=text: self.switch_callback(t) if self.switch_callback else None)
