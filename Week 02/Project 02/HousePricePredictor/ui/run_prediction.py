import ttkbootstrap as ttk
from ttkbootstrap.constants import *

class RunPredictionPage(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, padding=30, **kwargs)
        
        self.input_widgets = {} # Store dynamically created widgets
        
        # ----------------------------------------------------
        # TOP PANEL - Dataset & Training
        # ----------------------------------------------------
        self.top_panel = ttk.Labelframe(self, text=" 1. Load Dataset & Train ", padding=20, bootstyle="primary")
        self.top_panel.pack(fill=X, pady=(0, 20))
        
        row1 = ttk.Frame(self.top_panel)
        row1.pack(fill=X, pady=10)
        
        self.load_btn = ttk.Button(row1, text="Load CSV Dataset", bootstyle="info", width=20)
        self.load_btn.pack(side=LEFT, padx=(0, 15))
        
        self.file_lbl = ttk.Label(row1, text="No dataset loaded.", font=("Helvetica", 10, "italic"))
        self.file_lbl.pack(side=LEFT)
        
        row2 = ttk.Frame(self.top_panel)
        row2.pack(fill=X, pady=10)
        
        ttk.Label(row2, text="Select Target Column: ", font=("Helvetica", 10, "bold")).pack(side=LEFT, padx=(0, 10))
        self.target_cb = ttk.Combobox(row2, state="readonly", width=30)
        self.target_cb.pack(side=LEFT, padx=(0, 20))
        
        self.train_btn = ttk.Button(row2, text="Train Model", bootstyle="success", width=20, state="disabled")
        self.train_btn.pack(side=LEFT)
        
        # ----------------------------------------------------
        # BOTTOM LAYOUT - Prediction Inputs & Results
        # ----------------------------------------------------
        self.bottom_frame = ttk.Frame(self)
        self.bottom_frame.pack(fill=BOTH, expand=True)
        self.bottom_frame.columnconfigure(0, weight=1, pad=15)
        self.bottom_frame.columnconfigure(1, weight=1, pad=15)
        self.bottom_frame.rowconfigure(0, weight=1)
        
        # LEFT PANEL - Dynamic Information
        self.left_panel = ttk.Labelframe(self.bottom_frame, text=" 2. Input Values ", padding=20, bootstyle="secondary")
        self.left_panel.grid(row=0, column=0, sticky=NSEW, padx=(0, 10))
        
        self.form_container = ttk.Frame(self.left_panel)
        self.form_container.pack(fill=BOTH, expand=True)
        
        btn_frame = ttk.Frame(self.left_panel)
        btn_frame.pack(fill=X, pady=(25, 0))
        
        self.predict_btn = ttk.Button(btn_frame, text="Predict", bootstyle="success", width=20, state="disabled")
        self.predict_btn.pack(side=LEFT, padx=(0, 10))
        
        self.clear_btn = ttk.Button(btn_frame, text="Clear Fields", bootstyle="secondary", width=20)
        self.clear_btn.pack(side=LEFT)
        
        # RIGHT PANEL - Prediction Result
        self.right_panel = ttk.Labelframe(self.bottom_frame, text=" 3. Prediction Result ", padding=20, bootstyle="info")
        self.right_panel.grid(row=0, column=1, sticky=NSEW, padx=(10, 0))
        
        result_container = ttk.Frame(self.right_panel)
        result_container.place(relx=0.5, rely=0.5, anchor=CENTER)
        
        ttk.Label(result_container, text="Predicted Value", font=("Helvetica", 16)).pack(pady=(0, 10))
        
        self.price_lbl = ttk.Label(result_container, text="0.00", font=("Helvetica", 40, "bold"), bootstyle="success")
        self.price_lbl.pack(pady=(0, 40))
        
        info_frame = ttk.Frame(result_container)
        info_frame.pack(fill=X)
        
        self.lbl_1_title = ttk.Label(info_frame, text="Status:", font=("Helvetica", 11, "bold"))
        self.lbl_1_title.grid(row=0, column=0, sticky=W, pady=5, padx=10)
        self.lbl_1_val = ttk.Label(info_frame, text="Not Trained", font=("Helvetica", 11))
        self.lbl_1_val.grid(row=0, column=1, sticky=W, pady=5, padx=10)
        
        self.generate_form(None) # Show placeholder initially

    def generate_form(self, feature_metadata):
        for widget in self.form_container.winfo_children():
            widget.destroy()
        self.input_widgets.clear()
        
        if not feature_metadata:
            ttk.Label(self.form_container, text="Please load a dataset and train the model first.", bootstyle="warning").pack(pady=20)
            return
            
        features = feature_metadata.get("features", [])
        categorical_cols = feature_metadata.get("categorical_cols", [])
        categorical_classes = feature_metadata.get("categorical_classes", {})
        
        for feature in features:
            row = ttk.Frame(self.form_container)
            row.pack(fill=X, pady=5)
            
            lbl = ttk.Label(row, text=f"{feature}:", width=25, font=("Helvetica", 10))
            lbl.pack(side=LEFT)
            
            if feature in categorical_cols:
                classes = categorical_classes.get(feature, [])
                w = ttk.Combobox(row, state="readonly", values=classes)
                if classes:
                    w.current(0)
                w.pack(side=RIGHT, fill=X, expand=True)
            else:
                w = ttk.Entry(row)
                w.pack(side=RIGHT, fill=X, expand=True)
                
            self.input_widgets[feature] = w

    def get_input_values(self):
        values = {}
        for feature, widget in self.input_widgets.items():
            values[feature] = widget.get()
        return values

    def clear_inputs(self):
        for feature, widget in self.input_widgets.items():
            if isinstance(widget, ttk.Combobox):
                if widget['values']:
                    widget.current(0)
            elif isinstance(widget, ttk.Entry):
                widget.delete(0, 'end')

    def update_result(self, price_str, status_text):
        self.price_lbl.config(text=price_str)
        self.lbl_1_val.config(text=status_text, bootstyle="success")
        
    def reset_result(self, model_loaded=True):
        self.price_lbl.config(text="0.00")
        self.lbl_1_val.config(
            text="Ready" if model_loaded else "Not Trained", 
            bootstyle="success" if model_loaded else "warning"
        )
