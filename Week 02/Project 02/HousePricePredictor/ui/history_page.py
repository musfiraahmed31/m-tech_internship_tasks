import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class HistoryPage(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, padding=20, **kwargs)
        
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=X, pady=(0, 20))
        ttk.Label(header_frame, text="📊 Prediction History", font=("Helvetica", 24, "bold")).pack(anchor=W)
        ttk.Label(header_frame, text="View, search, filter, manage, and export all previous house price predictions.", 
                  font=("Helvetica", 12), bootstyle="secondary").pack(anchor=W, pady=(5, 0))
                  
        # Main Layout: Top (Toolbar+Cards), Middle (Filters + Table + Details), Bottom (Status)
        top_container = ttk.Frame(self)
        top_container.pack(fill=X, pady=(0, 15))
        
        # Toolbar
        self._build_toolbar(top_container)
        
        # Summary Cards
        cards_frame = ttk.Frame(self)
        cards_frame.pack(fill=X, pady=(0, 20))
        self._build_summary_cards(cards_frame)
        
        # Middle Layout: Left (Filters + Table), Right (Detail Panel)
        middle_container = ttk.Frame(self)
        middle_container.pack(fill=BOTH, expand=True)
        
        left_middle = ttk.Frame(middle_container)
        left_middle.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10))
        
        self.right_middle = ttk.Frame(middle_container, width=300)
        self.right_middle.pack(side=RIGHT, fill=Y)
        self.right_middle.pack_propagate(False)
        
        # Filters
        self._build_filters(left_middle)
        
        # Table
        self._build_table(left_middle)
        
        # Detail Panel
        self._build_detail_panel(self.right_middle)
        
        # Status Bar
        self._build_status_bar()
        
    def _build_toolbar(self, parent):
        tb = ttk.Frame(parent)
        tb.pack(fill=X)
        
        # Left side: Search
        self.search_var = ttk.StringVar()
        self.search_entry = ttk.Entry(tb, textvariable=self.search_var, width=30)
        self.search_entry.pack(side=LEFT, padx=(0, 5))
        
        self.search_btn = ttk.Button(tb, text="Search", bootstyle="primary")
        self.search_btn.pack(side=LEFT, padx=(0, 15))
        
        self.refresh_btn = ttk.Button(tb, text="Refresh", bootstyle="info")
        self.refresh_btn.pack(side=LEFT, padx=(0, 15))
        
        # Right side: Actions
        self.print_btn = ttk.Button(tb, text="Print Report", bootstyle="secondary")
        self.print_btn.pack(side=RIGHT, padx=(0, 0))
        
        self.export_pdf_btn = ttk.Button(tb, text="Export PDF", bootstyle="secondary")
        self.export_pdf_btn.pack(side=RIGHT, padx=(0, 10))
        
        self.export_csv_btn = ttk.Button(tb, text="Export CSV", bootstyle="secondary")
        self.export_csv_btn.pack(side=RIGHT, padx=(0, 10))
        
        self.delete_all_btn = ttk.Button(tb, text="Delete All", bootstyle="danger-outline")
        self.delete_all_btn.pack(side=RIGHT, padx=(0, 10))
        
        self.delete_btn = ttk.Button(tb, text="Delete Selected", bootstyle="danger")
        self.delete_btn.pack(side=RIGHT, padx=(0, 10))
        
    def _build_summary_cards(self, parent):
        metrics = [
            ("Total Predictions", "0"),
            ("Highest Price", "Rs. 0"),
            ("Lowest Price", "Rs. 0"),
            ("Average Price", "Rs. 0")
        ]
        
        self.summary_labels = {}
        for title, default_val in metrics:
            card = ttk.Frame(parent, bootstyle="secondary")
            card.pack(side=LEFT, fill=BOTH, expand=True, padx=5)
            
            inner = ttk.Frame(card, padding=15)
            inner.pack(fill=BOTH, expand=True)
            
            ttk.Label(inner, text=title, font=("Helvetica", 10, "bold"), bootstyle="secondary").pack(anchor=W)
            val_lbl = ttk.Label(inner, text=default_val, font=("Helvetica", 18, "bold"), bootstyle="primary")
            val_lbl.pack(anchor=W, pady=(5, 0))
            
            self.summary_labels[title] = val_lbl

    def _build_filters(self, parent):
        filter_frame = ttk.LabelFrame(parent, text="Filters", padding=10)
        filter_frame.pack(fill=X, pady=(0, 15))
        
        # Generic Search only
        ttk.Label(filter_frame, text="Search Data:").pack(side=LEFT, padx=(0, 5))
        
        # We'll use the search var already created in toolbar, or move it here. 
        # But toolbar already has a search box. Let's just put an apply button here.
        ttk.Label(filter_frame, text="Type in the search bar above to filter by any feature or value.", bootstyle="secondary").pack(side=LEFT, padx=(0, 15))
        
    def _build_table(self, parent):
        table_frame = ttk.Frame(parent)
        table_frame.pack(fill=BOTH, expand=True)
        
        columns = ("id", "date_time", "predicted_price", "features")
        
        # Scrollbars
        y_scroll = ttk.Scrollbar(table_frame, orient=VERTICAL)
        y_scroll.pack(side=RIGHT, fill=Y)
        
        x_scroll = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        x_scroll.pack(side=BOTTOM, fill=X)
        
        self.tree = ttk.Treeview(
            table_frame, 
            columns=columns, 
            show="headings", 
            yscrollcommand=y_scroll.set, 
            xscrollcommand=x_scroll.set,
            selectmode="extended"
        )
        y_scroll.config(command=self.tree.yview)
        x_scroll.config(command=self.tree.xview)
        self.tree.pack(fill=BOTH, expand=True)
        
        # Configure columns
        headers = {
            "id": ("ID", 50),
            "date_time": ("Date & Time", 150),
            "predicted_price": ("Predicted Value", 150),
            "features": ("Input Features", 500)
        }
        
        for col, (text, width) in headers.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor=W)

    def _build_detail_panel(self, parent):
        card = ttk.LabelFrame(parent, text="Prediction Details", padding=15)
        card.pack(fill=BOTH, expand=True)
        
        self.detail_vars = {}
        fields = [
            "Prediction ID", "Date", "Model Used", "Predicted Value"
        ]
        
        for field in fields:
            row = ttk.Frame(card)
            row.pack(fill=X, pady=5)
            
            ttk.Label(row, text=f"{field}:", font=("Helvetica", 10, "bold")).pack(anchor=W)
            
            val_lbl = ttk.Label(row, text="--", font=("Helvetica", 10), bootstyle="secondary")
            val_lbl.pack(anchor=W)
            
            self.detail_vars[field] = val_lbl
            
        ttk.Label(card, text="Features JSON:", font=("Helvetica", 10, "bold")).pack(anchor=W, pady=(10,5))
        self.features_txt = ttk.Text(card, height=10, width=30, font=("Consolas", 9))
        self.features_txt.pack(fill=BOTH, expand=True)
        self.features_txt.insert("1.0", "Select a prediction to view details.")
        self.features_txt.config(state="disabled")

    def _build_status_bar(self):
        status_frame = ttk.Frame(self)
        status_frame.pack(fill=X, side=BOTTOM, pady=(15, 0))
        
        self.db_status_lbl = ttk.Label(status_frame, text="Database Status: Connected", font=("Helvetica", 10), bootstyle="success")
        self.db_status_lbl.pack(side=LEFT)
        
        self.records_lbl = ttk.Label(status_frame, text="Total Records: 0 | Selected: 0", font=("Helvetica", 10), bootstyle="secondary")
        self.records_lbl.pack(side=RIGHT)
