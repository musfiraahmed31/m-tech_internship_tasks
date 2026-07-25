import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from database.db_service import DBService

class Dashboard(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, padding=30, **kwargs)
        
        self.db_service = DBService()
        
        # Welcome Section
        welcome_lbl = ttk.Label(
            self, 
            text="Welcome to Dashboard", 
            font=("Helvetica", 24, "bold")
        )
        welcome_lbl.pack(anchor=NW, pady=(0, 30))
        
        # Cards Container Frame
        self.cards_frame = ttk.Frame(self)
        self.cards_frame.pack(fill=X, expand=False)
        
        # Configure columns to distribute spacing evenly
        for i in range(2):
            self.cards_frame.columnconfigure(i, weight=1, pad=10)
            
        self.card_widgets = {}
        
        # We will populate these dynamically
        self.refresh_stats()

    def refresh_stats(self):
        # Clear existing cards
        for widget in self.cards_frame.winfo_children():
            widget.destroy()
            
        history = self.db_service.get_all_predictions()
        total_preds = len(history)
        
        recent_pred = "--"
        if history:
            last = history[-1]
            if 'predicted_price' in last:
                recent_pred = f"{float(last['predicted_price']):,.2f}"
            elif 'predicted_churn' in last:
                recent_pred = str(last['predicted_churn'])
            else:
                recent_pred = "Completed"
        
        stats = [
            {"title": "Total Predictions", "value": str(total_preds), "bootstyle": "primary", "icon": "📈"},
            {"title": "Recent Prediction", "value": recent_pred, "bootstyle": "success", "icon": "🎯"},
        ]
        
        # Generate statistic cards
        for i, stat in enumerate(stats):
            card = ttk.Frame(self.cards_frame, bootstyle=stat["bootstyle"], padding=20)
            card.grid(row=0, column=i, padx=10, sticky=EW)
            
            card_header = ttk.Frame(card, bootstyle=stat["bootstyle"])
            card_header.pack(fill=X)
            
            title = ttk.Label(
                card_header, 
                text=stat["title"], 
                font=("Helvetica", 12),
                bootstyle=f"inverse-{stat['bootstyle']}"
            )
            title.pack(side=LEFT)
            
            icon = ttk.Label(
                card_header,
                text=stat["icon"],
                font=("Helvetica", 16),
                bootstyle=f"inverse-{stat['bootstyle']}"
            )
            icon.pack(side=RIGHT)
            
            value = ttk.Label(
                card, 
                text=stat["value"], 
                font=("Helvetica", 24, "bold"),
                bootstyle=f"inverse-{stat['bootstyle']}"
            )
            value.pack(anchor=NW, pady=(15, 0))
